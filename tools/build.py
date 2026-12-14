#!/usr/bin/env python3
"""Generate site/index.html for the ECE 155 Fall 2026 project showcase.

To remove a team (e.g. an opt-out), delete its entry from PROJECTS and re-run.
"""
import html, pathlib

SITE_URL = "https://cong-harvard.github.io/ece155-showcase/"
e = html.escape

# media: ("file", "team01") = self-hosted clip in media/; ("url", "https://...mp4") = clip on the team's site;
#        ("youtube", "VIDEO_ID") = YouTube embed.
PROJECTS = [
    dict(id="cubicle-escape", name="Cubicle Escape", short="Tilting Maze",
         sub="A self-solving tilting maze",
         media=("file", "team06"),
         abstract=[
             "A ping-pong ball finds its own way out of an 8×8 maze.",
             "A webcam looks down on the board, software locates the walls and the ball, and A* plans the shortest route, replanning twice a second. A PID controller on each axis turns the distance to the next cell into a tilt, which an ESP32 drives through four linear actuators. In the team’s recorded demo run, the ball reached the goal in 24.5 seconds and held there.",
         ],
         team=["Alisona Le", "Aadil Nathani"],
         url="https://cubicle-escape.vercel.app/"),
    dict(id="bottle-fill", name="Bottle Fill Control", short="Bottle Fill",
         sub="Automatic water-level control for bottle filling",
         media=("file", "team04"),
         abstract=[
             "Filling by time or by volume only works if you already know the bottle.",
             "This station needs no setup: a time-of-flight sensor measures the water level, an Arduino computes the error, and a pump closes the loop to fill an opaque bottle to 15 mm below its own rim. In final tests it stopped within 3 mm of the target.",
         ],
         team=["Ian Toyota", "Laura Lopez Reyna", "Eunice Park"],
         url="https://ekpark-27.github.io/team4-bottle-fill/"),
    dict(id="e-assist", name="Terrain-Aware E-Assist", short="E-Bike Assist",
         sub="An e-bike that feels the hill and the rider",
         media=("file", "team03"),
         abstract=[
             "Most low-cost e-bike kits give the same push on flat ground as on a steep climb.",
             "This team converted an ordinary bicycle into an electric-assist bike whose motor current follows how hard the rider pedals and how steep the road is, and cuts out the moment the rider brakes. Two control loops run on a single ESP32, with an inner loop correcting the motor current every 10 ms.",
         ],
         team=["Gladys Kozyra", "Oscar Vazquez", "Juan Morales", "Caitlyn Gonzalez"],
         url="https://caitlyngonzalez.github.io/ECE155teamproject/"),
    dict(id="ph-cstr", name="pH-Regulating CSTR", short="pH Reactor",
         sub="Holding pH steady in a tabletop stirred-tank reactor",
         media=("youtube", "OGog6t_FEfg"),
         abstract=[
             "pH responds nonlinearly to acid, and a stirred tank reacts slowly and with delay, so holding pH steady takes feedback.",
             "This team designed a 3D-printed tabletop continuous stirred-tank reactor in which an Arduino PI loop doses vinegar to hold a target pH, built around a custom carrier PCB with pumps and a live pH readout.",
         ],
         team=["Philipos Alebachew", "Asaf Balaga", "Karis Ka"],
         url="https://phcstr.pages.dev/"),
    dict(id="furuta", name="Self-Balancing Furuta Pendulum", short="Furuta Pendulum",
         sub="A rotary inverted pendulum",
         media=("youtube", "gKEkH8jLOlI"),
         abstract=[
             "A dry-erase marker balanced upright by a spinning arm beneath it.",
             "Held upright, the marker sits at an unstable equilibrium: it stays up only while something keeps correcting it. Here that is a discrete-time LQR controller running 200 times a second. The project grew out of a marker-balancing exercise from a guest lecture by Prof. Na Li.",
         ],
         team=["Susanna Barouch", "Diego Cuevas Vega"],
         url="https://dicuve06.github.io/SelfBalancingMarker/"),
    dict(id="apex", name="Apex", short="Apex Solar Tracker",
         sub="A single-axis solar tracker",
         media=("file", "team02"),
         abstract=[
             "A low-cost solar tracker that turns its panel to follow the sun from sunrise to sunset.",
             "Four light sensors at the corners of a 3D-printed panel detect which way the light is brighter, and a Raspberry Pi Pico steps a micro servo until the panel faces the light. On the bench the panel followed a moving lamp across about 95° while holding its load power close to target, and the team’s interactive digital twin compares tracking against a fixed panel.",
         ],
         team=["Antonia Kolb", "Alex Ko"],
         url="https://apexece155.vercel.app/"),
    dict(id="snaky", name="Snaky", short="Snake Robot",
         sub="A snake robot with feedback-controlled steering",
         media=("file", "team05"),
         abstract=[
             "A modular, 3D-printed snake robot whose motors only change the shape of its body; friction between its wheels and the floor turns that shape change into forward motion and steering.",
             "The team built and tested the physical robot and developed a Webots simulation to study how a bias added to the joint angles steers the snake, then compared feedback strategies for holding a heading under disturbances.",
         ],
         team=["Sara Tomas", "Allen Garcia", "Emmanuel Muriuki", "Zach Facey"],
         url="https://allenjavil.github.io/snaky-es155/"),
    dict(id="temperature", name="Closed-Loop Temperature Control", short="Temperature Control",
         sub="Holding a local temperature with a variable-duty fan",
         media=("file", "team07"),
         abstract=[
             "Comfort depends on the temperature right around a person, not the room average.",
             "This team built a small closed-loop system that holds the temperature at one spot at a user-set target by changing how long a fan runs. A PI controller, designed from a model identified from measured data, drives the error to near zero and settles in about two minutes. On demo day it ran live, with a dashboard plotting every reading (video shown at 3× speed).",
         ],
         team=["Ru Jia", "Nina Lin", "Lena Xie"],
         url="https://ru-jia.github.io/TEG_scheduler/report/"),
    dict(id="wireless-power", name="Where Coils Won’t Foil", short="Wireless Power",
         sub="Voltage regulation for wireless power transfer",
         media=("file", "team01"),
         abstract=[
             "Wireless power transfer removes the wires between a source and a load, but the voltage a receiver sees changes whenever the coils move.",
             "This team built a resonant wireless-power platform and a feedback controller that measures the receiver’s output voltage and adjusts the transmitter’s buck-converter duty cycle, holding the output at a 1.3 V reference as coil separation and alignment change.",
         ],
         team=["Afza Ahsan", "Leen Maksoud", "Sophia Khan", "Lillie Tyrrell"],
         url="https://lillietyrrell.github.io/When-Coils-Won-t-Foil-ECE-155-Website-FA26/"),
    dict(id="quadrotor", name="Autonomous Quadrotor", short="Quadrotor",
         sub="A quadrotor that flies itself",
         media=("file", "team10"),
         abstract=[
             "Type one command and this small quadrotor takes off, climbs to a set height, holds its position over the launch spot and lands, with no pilot and no radio transmitter.",
             "A quadrotor cannot hover without feedback: the slightest tilt sends it sliding away. The team’s controller measures the drone’s motion and corrects it hundreds of times per second, ramping the altitude reference no faster than 0.25 m/s.",
         ],
         team=["Sasha Caracalos", "Dandi Desta", "Mansour Doumbia", "Ali Sediqe"],
         url="https://mansourdoumbia.github.io/ece155-team10-website/"),
]


def media_html(p):
    kind, ref = p["media"]
    label = f"Video of the {e(p['name'])} project"
    if kind == "file":
        return (f'<div class="media" style="background-image:url(media/{ref}-bg.jpg)">'
                f'<video src="media/{ref}.mp4" poster="media/{ref}.jpg" autoplay muted loop playsinline '
                f'preload="metadata" aria-label="{label}"></video></div>')
    if kind == "url":
        return (f'<div class="media"><video src="{e(ref)}" autoplay muted loop playsinline '
                f'preload="metadata" aria-label="{label}"></video></div>')
    src = (f"https://www.youtube-nocookie.com/embed/{ref}?autoplay=1&amp;mute=1&amp;loop=1&amp;playlist={ref}"
           f"&amp;controls=0&amp;playsinline=1&amp;rel=0&amp;modestbranding=1")
    return (f'<div class="media yt"><iframe src="{src}" title="{label}" loading="lazy" '
            f'allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe></div>')


def row(p):
    paras = "".join(f"<p>{e(t)}</p>" for t in p["abstract"])
    return f'''
    <article class="proj" id="{p['id']}">
      {media_html(p)}
      <div class="info">
        <h3>{e(p['name'])}</h3>
        <p class="sub">{e(p['sub'])}</p>
        <div class="abs">{paras}</div>
        <p class="team"><span>Team</span>{e(', '.join(p['team']))}</p>
        <div class="acts">
          <a class="go" href="{e(p['url'])}" target="_blank" rel="noopener">Visit project website <span aria-hidden="true">→</span></a>
          <a class="top" href="#projects">All projects ↑</a>
        </div>
      </div>
    </article>'''


jump = "".join(f'<a href="#{p["id"]}">{e(p["short"])}</a>' for p in PROJECTS)
rows = "".join(row(p) for p in PROJECTS)

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ECE 155 Systems &amp; Control: Fall 2026 Project Showcase | Harvard SEAS</title>
<meta name="description" content="Student-built feedback-control systems from ECE 155 Systems and Control at Harvard SEAS, Fall 2026. Every project is built from scratch, on real hardware, for under $120.">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE_URL}">
<meta property="og:title" content="ECE 155 Systems &amp; Control: Fall 2026 Project Showcase">
<meta property="og:description" content="Feedback-control systems built from scratch by Harvard SEAS students, from a self-flying quadrotor to a self-solving maze.">
<meta property="og:image" content="{SITE_URL}img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23a41034'/%3E%3Cpath d='M7 20h5l3-8 3 12 3-7h4' fill='none' stroke='white' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E">
<style>
  :root {{
    --crimson: #a41034; --crimson-d: #6e0821; --ink: #1c1a1a; --muted: #5f5a58;
    --line: #e7e1dc; --paper: #f8f6f4;
    --serif: "Iowan Old Style", "Palatino Linotype", Palatino, Georgia, serif;
    --sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  }}
  * {{ box-sizing: border-box; min-width: 0; }}
  html {{ scroll-behavior: smooth; scroll-padding-top: 16px; }}
  body {{ margin: 0; font-family: var(--sans); color: var(--ink); background: var(--paper); line-height: 1.6; -webkit-font-smoothing: antialiased; }}
  a {{ color: inherit; }}
  .wrap {{ max-width: 1180px; margin: 0 auto; padding: 0 24px; }}
  @media (prefers-reduced-motion: reduce) {{ * {{ transition: none !important; scroll-behavior: auto !important; }} }}
</style>
</head>
<body>

<style>
  header.hero {{ background: var(--crimson); color: #fff; }}
  .hero .wrap {{ padding-top: 56px; padding-bottom: 44px; }}
  .eyebrow {{ font-size: 15px; font-weight: 600; margin: 0 0 14px; }}
  .hero h1 {{ font-family: var(--serif); font-weight: 600; font-size: clamp(38px, 5.6vw, 64px); line-height: 1.05; margin: 0 0 10px; }}
  .subtitle {{ font-family: var(--serif); font-size: clamp(22px, 2.4vw, 30px); line-height: 1.2; margin: 0 0 22px; }}
  .credits {{ margin: 0; font-size: 16px; line-height: 1.7; }}
  .credits span {{ font-weight: 700; }}
  section.intro {{ background: linear-gradient(rgba(255,255,255,.66), rgba(255,255,255,.66)), #f3efec url(img/hero.jpg) center 62% / cover no-repeat; }}
  section.intro .wrap {{ padding-top: 40px; padding-bottom: 40px; }}
  .intro .card {{ background: rgba(255,255,255,.4); border: 1px solid rgba(164,16,52,.18); border-top: 4px solid var(--crimson); border-radius: 10px; padding: 28px; }}
  .intro .lede {{ margin: 0; font-size: clamp(17px, 1.6vw, 19px); line-height: 1.6; color: var(--ink); }}
  .intro .lede strong {{ color: var(--crimson); font-weight: 700; }}
  @media (max-width: 600px) {{ section.intro {{ background-position: 78% 60%; }} section.intro .wrap {{ padding-top: 28px; padding-bottom: 28px; }} .intro .card {{ padding: 18px; }} }}
</style>
<header class="hero">
  <div class="wrap">
    <p class="eyebrow">Harvard John A. Paulson School of Engineering and Applied Sciences</p>
    <h1>ECE 155 Systems and Control</h1>
    <p class="subtitle">Student Project Showcase · Fall 2026</p>
    <p class="credits"><span>Instructors:</span> Prof. Na Li and Prof. Hank Yang<br><span>Lab support:</span> Champa Gururaj, ALL Lab, Harvard SEAS</p>
  </div>
</header>
<section class="intro" aria-label="About this showcase">
  <div class="wrap">
    <div class="card">
      <p class="lede">This page showcases the Fall 2026 course projects from ECE 155 Systems and Control at Harvard SEAS. Over one short semester, student teams designed the mechanics and electronics, wrote the embedded code, modeled their systems and tuned the controllers themselves. <strong>Every project is built from scratch, on real hardware, for under $120 per project.</strong> The results range from a ping-pong maze that physically solves itself to a quadrotor that flies itself. Check out the details below!</p>
    </div>
  </div>
</section>

<style>
  nav.jump {{ background: #fff; border-bottom: 1px solid var(--line); }}
  nav.jump .wrap {{ padding-top: 22px; padding-bottom: 22px; }}
  nav.jump h2 {{ font-size: 13px; font-weight: 700; color: var(--crimson); margin: 0 0 12px; }}
  nav.jump .links {{ display: flex; flex-wrap: wrap; gap: 8px; }}
  nav.jump a {{ text-decoration: none; font-size: 15px; font-weight: 600; padding: 8px 14px; border-radius: 999px; border: 1.5px solid var(--crimson); color: var(--crimson); }}
  nav.jump a:hover, nav.jump a:focus-visible {{ background: var(--crimson); color: #fff; }}
</style>
<nav class="jump" id="projects" aria-label="Jump to a project">
  <div class="wrap">
    <h2>Jump to a project</h2>
    <div class="links">{jump}</div>
  </div>
</nav>

<style>
  main {{ padding: 44px 0 16px; }}
  .proj {{ display: grid; grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr); gap: 40px; align-items: center; background: #fff; border: 1px solid var(--line); border-top: 4px solid var(--crimson); border-radius: 10px; padding: 28px; margin-bottom: 32px; }}
  .media {{ position: relative; aspect-ratio: 4 / 3; border-radius: 8px; overflow: hidden; background: #161414 center / cover no-repeat; }}
  .media video, .media iframe {{ position: absolute; inset: 0; width: 100%; height: 100%; border: 0; object-fit: contain; display: block; }}
  .media.yt {{ background: #000; }}
  .info h3 {{ font-family: var(--serif); font-size: clamp(28px, 3vw, 38px); font-weight: 600; line-height: 1.1; margin: 0 0 6px; }}
  .sub {{ margin: 0 0 16px; color: var(--crimson); font-weight: 600; font-size: 16px; }}
  .abs p {{ margin: 0 0 12px; font-size: 16px; }}
  .abs p:first-child {{ font-weight: 600; }}
  .team {{ margin: 18px 0 20px; padding-top: 14px; border-top: 1px solid var(--line); font-size: 15.5px; }}
  .team span {{ display: block; font-size: 13px; color: var(--muted); font-weight: 700; margin-bottom: 2px; }}
  .acts {{ display: flex; flex-wrap: wrap; align-items: center; gap: 12px 20px; }}
  .go {{ display: inline-block; background: var(--crimson); color: #fff; text-decoration: none; font-weight: 600; font-size: 15.5px; padding: 11px 18px; border-radius: 6px; }}
  .go:hover {{ background: var(--crimson-d); }}
  .top {{ font-size: 14px; color: var(--muted); text-decoration: none; }}
  .top:hover {{ color: var(--crimson); }}
  @media (max-width: 860px) {{ .proj {{ grid-template-columns: 1fr; gap: 22px; padding: 18px; }} }}
</style>
<main>
  <div class="wrap">{rows}
  </div>
</main>

<style>
  section.hire {{ background: var(--crimson-d); color: #fff; margin-top: 24px; }}
  section.hire .wrap {{ padding-top: 56px; padding-bottom: 56px; display: grid; grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr); gap: 32px; align-items: center; }}
  section.hire h2 {{ font-family: var(--serif); font-size: clamp(28px, 3vw, 38px); font-weight: 600; line-height: 1.1; margin: 0 0 12px; }}
  section.hire p {{ margin: 0; font-size: 17px; }}
  .contact {{ display: grid; grid-template-columns: max-content; gap: 10px; justify-content: start; }}
  .contact a {{ display: block; text-align: center; text-decoration: none; padding: 11px 18px; border-radius: 6px; font-weight: 600; font-size: 16px; }}
  .contact a.p {{ background: #fff; color: var(--crimson-d); }}
  .contact a.s {{ border: 1.5px solid rgba(255,255,255,.8); color: #fff; }}
  section.thanks .wrap {{ padding-top: 44px; padding-bottom: 8px; }}
  section.thanks h2 {{ font-family: var(--serif); font-size: 26px; font-weight: 600; margin: 0 0 10px; color: var(--crimson); }}
  section.thanks p {{ margin: 0; font-size: 16.5px; max-width: 60em; }}
  footer {{ padding: 28px 0 52px; color: var(--muted); font-size: 14px; }}
  footer p {{ margin: 0 0 6px; }}
  @media (max-width: 860px) {{ section.hire .wrap {{ grid-template-columns: 1fr; }} }}
</style>
<section class="hire" id="opportunities">
  <div class="wrap">
    <div>
      <h2>Connect with our students</h2>
      <p>Looking for interns, research assistants or new hires with hands-on experience in sensing, embedded systems and feedback control? If a project here catches your eye, feel free to reach out to the students directly, or contact Prof. Na Li, who would be happy to introduce you.</p>
    </div>
    <div class="contact">
      <a class="p" href="mailto:nali@seas.harvard.edu?subject=ECE%20155%20project%20showcase">nali@seas.harvard.edu</a>
      <a class="s" href="mailto:nalicds@hotmail.com?subject=ECE%20155%20project%20showcase">nalicds@hotmail.com</a>
    </div>
  </div>
</section>

<section class="thanks" id="acknowledgments">
  <div class="wrap">
    <h2>Acknowledgments</h2>
    <p>We thank our teaching fellows for their support: Saba Zerefa, Ping Sun and Matthias Jammot (PhD students), and Kodi Kim, Kieran McDaniel and Angelia Wong (College students). We also thank Champa Gururaj and everyone in the ALL Lab at Harvard SEAS for their lab support.</p>
  </div>
</section>

<footer>
  <div class="wrap">
    <p>ECE 155 Systems and Control · Harvard John A. Paulson School of Engineering and Applied Sciences · Fall 2026 · Instructors: Prof. Na Li and Prof. Hank Yang</p>
    <p>Videos and project websites are by the student teams.</p>
  </div>
</footer>

<script>
{{
  const vids = [...document.querySelectorAll('.media video')];
  for (const v of vids) {{
    v.muted = true;
    v.addEventListener('error', () => {{ v.controls = true; }});
  }}
  if ('IntersectionObserver' in window) {{
    const io = new IntersectionObserver(entries => {{
      for (const en of entries) {{
        const v = en.target;
        if (en.isIntersecting) {{ const p = v.play(); if (p) p.catch(() => {{ v.controls = true; }}); }}
        else v.pause();
      }}
    }}, {{ threshold: 0.25 }});
    for (const v of vids) io.observe(v);
  }}
}}
</script>
</body>
</html>
'''

out = pathlib.Path(__file__).resolve().parent.parent / "index.html"
out.write_text(page, encoding="utf-8")
print("wrote", out, len(PROJECTS), "projects,", sum(len(p["team"]) for p in PROJECTS), "students")
