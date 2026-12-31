// Testes unitários das funções puras da Seu Auditor de Segurança (camada original +
// DEEP INTELLIGENCE 2.0). Extrai o trecho entre os marcadores do
// index.ts da Edge Function e roda com node, sem rede e sem segredos.
// Uso: node ~/workspace/<seu-projeto>/
import { readFileSync } from "node:fs";
import assert from "node:assert";

const caminho = process.env.CYBER_HUNTER_INDEX ||
  `${process.env.HOME}/workspace/sua-plataforma-projeto/supabase/functions/seu-auditor/index.ts`;
const fonte = readFileSync(caminho, "utf8");
const inicio = fonte.indexOf("// === FUNCOES PURAS INICIO ===");
const fim = fonte.indexOf("// === FUNCOES PURAS FIM ===");
assert(inicio >= 0 && fim > inicio, "marcadores de funções puras não encontrados");
const codigo = fonte.slice(inicio, fim);
const api = new Function(`${codigo}; return {
  normalizarUrl, categoriaBloqueada, ipPrivado, saltoPermitido, apexDominio,
  nivelDoScore, faixaRisco, scoreGeralPonderado, limitarScore,
  bucketIndicador, normalizarEvidencia, gravidadeDosPontos,
  construirRelacionamentos, detectarFalsificacao,
  interpretarUrlhaus, interpretarPhishtank, interpretarSafeBrowsing,
  interpretarVirusTotal, PESOS_SUBSCORES, FAIXAS_RISCO,
  construirAchados, contadoresGravidade, gravidadeAchado,
};`)();

let total = 0;
function teste(nome, fn) { fn(); total++; console.log("ok -", nome); }

// Faixas Deep exatas 0-19/20-39/40-59/60-79/80-100
teste("faixas de risco Deep", () => {
  assert.equal(api.faixaRisco(0).id, "poucos_indicadores");
  assert.equal(api.faixaRisco(19).id, "poucos_indicadores");
  assert.equal(api.faixaRisco(20).id, "atencao");
  assert.equal(api.faixaRisco(39).id, "atencao");
  assert.equal(api.faixaRisco(40).id, "moderado");
  assert.equal(api.faixaRisco(59).id, "moderado");
  assert.equal(api.faixaRisco(60).id, "elevado");
  assert.equal(api.faixaRisco(79).id, "elevado");
  assert.equal(api.faixaRisco(80).id, "critico");
  assert.equal(api.faixaRisco(100).id, "critico");
  assert.equal(api.faixaRisco(999).id, "critico");
  assert.equal(api.faixaRisco(-5).id, "poucos_indicadores");
});

// Metodologia ponderada: pesos somam 1 e score é média ponderada
teste("score geral ponderado", () => {
  const soma = Object.values(api.PESOS_SUBSCORES).reduce((a, b) => a + b, 0);
  assert(Math.abs(soma - 1) < 1e-9, "pesos devem somar 1");
  assert.equal(api.scoreGeralPonderado({}), 0);
  assert.equal(api.scoreGeralPonderado({
    seguranca_tecnica: 100, transparencia_empresarial: 100,
    reputacao_publica: 100, regularidade_regulatoria: 100,
    risco_fraude: 100 }), 100);
  // só fraude 100 (peso .30) = 30
  assert.equal(api.scoreGeralPonderado({ risco_fraude: 100 }), 30);
  // fraude 50*.3=15 + reputação 40*.25=10 + técnica 20*.2=4 = 29
  assert.equal(api.scoreGeralPonderado({
    risco_fraude: 50, reputacao_publica: 40, seguranca_tecnica: 20 }), 29);
  assert.equal(api.limitarScore(150), 100);
  assert.equal(api.limitarScore(-1), 0);
});

// Guardas herdadas continuam valendo
teste("guarda SSRF e categoria bloqueada", () => {
  assert.equal(api.ipPrivado("127.0.0.1"), true);
  assert.equal(api.ipPrivado("169.254.169.254"), true);
  assert.equal(api.ipPrivado("10.0.0.5"), true);
  assert.equal(api.ipPrivado("8.8.8.8"), false);
  assert.equal(api.saltoPermitido(new URL("http://127.0.0.1/")), false);
  assert.equal(api.saltoPermitido(new URL("https://example.com:8443/")), false);
  assert.equal(api.saltoPermitido(new URL("https://example.com/")), true);
  // domínio sintético da categoria bloqueada (nenhum operador real)
  assert.equal(api.categoriaBloqueada(new URL("https://cassino-exemplo.invalid/")), true);
  assert.equal(api.categoriaBloqueada(new URL("https://example.com/")), false);
  assert.equal(api.categoriaBloqueada(new URL("https://betania.example.com/")), false);
});

// Buckets e gravidade
teste("buckets de indicador e gravidade", () => {
  assert.equal(api.bucketIndicador("sem_https"), "seguranca_tecnica");
  assert.equal(api.bucketIndicador("alerta_reputacao"), "reputacao_publica");
  assert.equal(api.bucketIndicador("licenca_declarada_nao_verificada"),
    "regularidade_regulatoria");
  assert.equal(api.bucketIndicador("desconhecido"), "risco_fraude");
  assert.equal(api.gravidadeDosPontos(25), "critica");
  assert.equal(api.gravidadeDosPontos(15), "alta");
  assert.equal(api.gravidadeDosPontos(8), "media");
  assert.equal(api.gravidadeDosPontos(1), "baixa");
  assert.equal(api.gravidadeDosPontos(0), "informativa");
});

// Classificação de evidência com valores seguros
teste("normalizar evidência", () => {
  const e = api.normalizarEvidencia({ categoria: "reputacao", titulo: "X",
    confianca: "altissima", classificacao: "certeza", gravidade: "total" });
  assert.equal(e.confianca, "media");
  assert.equal(e.classificacao, "nao_verificado");
  assert.equal(e.gravidade, "informativa");
  const ok = api.normalizarEvidencia({ categoria: "dominio", titulo: "RDAP",
    observacao: "obs", fonte: "RDAP", metodo: "consulta",
    confianca: "alta", classificacao: "fato", gravidade: "baixa" });
  assert.equal(ok.classificacao, "fato");
  assert.equal(ok.confianca, "alta");
});

// Relacionamentos: evidência e aviso anti-conclusão
teste("construir relacionamentos", () => {
  const r = api.construirRelacionamentos({
    dominio: "loja.example.com",
    subdominios: ["www.loja.example.com", "api.loja.example.com"],
    redirects: [{ de: "https://loja.example.com/", para: "https://www.loja.example.com/" }],
    nameservers: ["ns1.exemplo.net"], mx: ["10 mail.loja.example.com"],
  });
  assert(r.nos.some((n) => n.id === "loja.example.com" && n.tipo === "alvo"));
  assert(r.arestas.some((a) => a.relacao === "subdominio_certificado"));
  assert(r.arestas.some((a) => a.relacao === "redirecionamento"));
  assert(r.arestas.some((a) => a.relacao === "dns"));
  assert(r.arestas.some((a) => a.relacao === "email"));
  assert(r.aviso.includes("não prova mesma organização"));
  // sem auto-aresta nem duplicada
  assert(!r.arestas.some((a) => a.de === a.para));
});

// Falsificação de marca
teste("detectar falsificação", () => {
  const sub = api.detectarFalsificacao("paypal.exemplo-malicioso.com",
    "exemplo-malicioso.com");
  assert(sub.some((a) => a.tipo === "marca_em_subdominio"));
  const homo = api.detectarFalsificacao("paypa1.com", "paypa1.com");
  assert(homo.some((a) => a.tipo === "homografo"));
  const legit = api.detectarFalsificacao("www.example.com", "example.com");
  assert.equal(legit.length, 0);
});

// Intérpretes de reputação com fixtures (sem acessar domínio malicioso)
teste("interpretar URLhaus (fixture)", () => {
  assert.equal(api.interpretarUrlhaus(
    { query_status: "ok", urls: [{}, {}] }).estado, "alerta");
  assert.equal(api.interpretarUrlhaus(
    { query_status: "no_results" }).estado, "sem_alerta");
  assert.equal(api.interpretarUrlhaus(null).estado, "indisponivel");
});
teste("interpretar PhishTank (fixture)", () => {
  assert.equal(api.interpretarPhishtank(
    { results: { in_database: true, verified: true } }).estado, "alerta");
  assert.equal(api.interpretarPhishtank(
    { results: { in_database: true, verified: false } }).estado, "suspeita");
  assert.equal(api.interpretarPhishtank(
    { results: { in_database: false } }).estado, "sem_alerta");
  assert.equal(api.interpretarPhishtank({}).estado, "indisponivel");
});
teste("interpretar Safe Browsing (fixture)", () => {
  assert.equal(api.interpretarSafeBrowsing(
    { matches: [{ threatType: "SOCIAL_ENGINEERING" }] }).estado, "alerta");
  assert.equal(api.interpretarSafeBrowsing({}).estado, "sem_alerta");
});
teste("interpretar VirusTotal (fixture)", () => {
  assert.equal(api.interpretarVirusTotal({ data: { attributes:
    { last_analysis_stats: { malicious: 3, suspicious: 1 } } } }).estado, "alerta");
  assert.equal(api.interpretarVirusTotal({ data: { attributes:
    { last_analysis_stats: { malicious: 0, suspicious: 0 } } } }).estado, "sem_alerta");
  assert.equal(api.interpretarVirusTotal(null).estado, "indisponivel");
});

// Diagnóstico de achados: 9 campos, gravidades, cabeçalho nunca crítico
teste("achados diagnosticados", () => {
  const achados = api.construirAchados(
    [{ id: "formulario_senha_http", titulo: "Campo de senha em página HTTP",
       pontos: 25, detalhe: "Senha em HTTP." },
     { id: "cabecalhos_ausentes", titulo: "Poucos cabeçalhos", pontos: 6,
       detalhe: "Ausentes: vários." },
     { id: "urgencia", titulo: "Pressão de urgência", pontos: 10,
       detalhe: "Só hoje." }],
    { cabecalhos: [
      { nome: "HSTS", presente: false },
      { nome: "Content-Security-Policy", presente: false },
      { nome: "X-Frame-Options", presente: false },
      { nome: "Referrer-Policy", presente: true, valor: "no-referrer" }] },
    { url: "http://exemplo.test/login" });
  const campos = ["nome", "descricao_tecnica", "url_componente",
    "evidencia_observada", "impacto_potencial", "gravidade",
    "nivel_confianca", "recomendacao_correcao", "referencia_tecnica"];
  for (const a of achados) {
    for (const c of campos) assert(a[c], `campo ${c} faltando em ${a.nome}`);
    assert(["CRÍTICA", "ALTA", "MÉDIA", "BAIXA", "INFORMATIVA"]
      .includes(a.gravidade));
  }
  const cabecalhos = achados.filter((a) => a.nome.startsWith("Cabeçalho"));
  assert.equal(cabecalhos.length, 3);
  assert(cabecalhos.every((a) => a.gravidade !== "CRÍTICA" &&
    a.gravidade !== "ALTA"), "cabeçalho ausente nunca é crítico/alto");
  assert.equal(cabecalhos.find((a) => a.nome.includes("HSTS")).gravidade, "MÉDIA");
  assert.equal(cabecalhos.find((a) => a.nome.includes("X-Frame")).gravidade, "BAIXA");
  assert.equal(achados[0].gravidade, "CRÍTICA"); // ordenado por gravidade
  const cont = api.contadoresGravidade(achados);
  assert.equal(cont["CRÍTICA"], 1);
  assert.equal(cont["MÉDIA"], 3); // urgência + HSTS + CSP
  assert.equal(cont["BAIXA"], 1);
  assert.equal(api.gravidadeAchado(0), "INFORMATIVA");
});

console.log(`\n${total}/${total} testes puros aprovados`);
