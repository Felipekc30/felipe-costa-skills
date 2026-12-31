# Living scenes engine detail

Engine parameters, particle choices, the approved reference pattern and the user clip builder for documentary episodes. Open with `muse.read` before rendering living scenes or building an episode from a user clip.

## Give scenes life and expression

- Documentary episodes need images with life and expression when they are shown, so a plain zoom in or out on a still is not the standard for that format. Episodes already produced and queued before a visual standard changes are not remade or republished without a new order, and a new standard is proven on one episode for approval before it becomes the queue standard.

- Use the reusable engine `scripts/cenas_vivas.py` in this skill folder (`render_cena`) instead of hand-writing zoompan per episode. It renders each scene with three-plane parallax (blurred darkened background drifting slowly, sharp centre object with dramatic eased push-in and pan, themed foreground particles at two depths with the near ones large and blurred), a breathing light pulse on the spoken object, a light sweep across the scene, vignette, and, at the strong narration instant of that scene, an impact shake with decay plus a decaying flash and a particle burst. Transitions between scenes carry energy (xfade zoomin/circleopen/smoothleft/smoothright, plain fade only for a calm closing), never fade on every cut.

- Choose particles by the scene theme: fagulhas/brasas for fire and explosion, poeira for dust and atmosphere, neve for ice and global winter, gotas for rain and ocean, estrelas for deep space. Set `impacto_em` to the second inside the scene where the narration hits the strong word (impact, collision, explosion) so the approach accelerates into it and the shake and flash land on the spoken beat. Calm scenes get no shake, a slower push and a lower breathing pulse.

- Expression without turning documentary into a cartoon: the object or creature reacts through light and motion (breathing glow, approach, particle burst, shake), never drawn eyes or faces on a planet or animal. A creature scene may breathe stronger (`respiracao` higher) so it feels alive while staying premium.

- Declare the honest limit when reporting: this is layered motion built from the generated scene image, not generated video clip by clip. Real generated clips remain a separate route subject to the shared generation limit. Never present layered motion as generated footage.

- Gate the movement itself before delivery: extract frames from the start, middle and end of at least two scenes of the final file and confirm the object grew/moved between them, particles are present, and the impact frame is brighter/shaken against its neighbours. A scene that renders static is a failed build, same as silent audio.

- Reference pattern to reproduce from the clips the user sent and approved: (1) astronaut from behind as a dark foreground presence, camera slowly orbiting him while the planet enters from the left and the Sun rises with a horizontal flare, nebula and stars behind. (2) a real city street with two giant planets filling the sky, camera travelling forward. (3) a teal planet with glowing meteors falling through nebula, camera orbiting away. The spirit to reproduce: character/object in the foreground with presence, camera continuously travelling, living layered background, real depth between foreground, subject and background, cinematic light flare, and never a centred still with a timid zoom.

- A real clip the user sends can enter as a base scene of new episodes, not only as reference, when they ask for episodes built from it. Use `scripts/build_episodio_clipe.py <episode folder>` with `work/config.py` and `work/clipe-referencia.mp4`: the clip opens the episode and returns reversed at the closing (new camera movement), stretched in cinematic slow motion to its scene duration, completed by living scenes in the same spirit. Theme matches what the clip actually shows, script is original, and the clip's own audio is replaced by the series narration and bed. Number after the current queue and deliver for visual approval before publishing. The hourly queue already produced is not touched.

