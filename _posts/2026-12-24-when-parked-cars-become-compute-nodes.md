---
layout: post
title: When Parked Cars Become Compute Nodes
date: 2026-12-24
description: Revisiting a rejected 2024 position paper on parked-vehicle compute—updated with 2026 numbers, what industry has (and hasn't) done since, and where I'd take the idea now.
---

## An idea that sat in a folder for two years

Back in late 2024, during my PhD at USC, I got stuck on a question that felt almost too obvious to ignore: we were packing more and more AI silicon into cars, and yet most cars spend roughly 95% of their lives parked. In the U.S., the average driver spends about an hour a day behind the wheel. For the other 23 hours, all that compute sits idle in driveways, garages, and parking lots.

I wrote up a position paper around that observation—*On-wheel Compute Powerhouses: The Future of Assisted Driving Vehicles*—and submitted it. It didn’t get accepted. At the time, I didn’t have the bandwidth to push it through another round, and like a lot of grad-school side ideas, the PDF ended up buried under the dust of newer responsibilities.

Lately, I’ve been going back through old drafts and half-finished threads from my PhD. Of all of them, this is the one closest to my heart. Partly because the core intuition still feels right, and partly because while the paper sat untouched on my hard drive, the world around it changed dramatically.

## What changed while I wasn’t looking (2024 → 2026)

When I reopened the 2024 draft this week, the first thing that jumped out was how small our baseline numbers already look. In 2024, we anchored the paper on Tesla’s HW3 (36 TOPS) and HW4 (50 TOPS), roughly 54 million vehicles with some degree of automation worldwide, and Waymo operating in three U.S. cities. By late 2026, the scale is on a completely different curve.

<div class="post-table" role="region" aria-label="On-wheel compute and fleet comparison between 2024 and 2026" tabindex="0"><table>
<thead>
<tr>
<th>Metric</th>
<th>2024 (when I wrote the paper)</th>
<th>Late 2026 update</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>Vehicle AI silicon</strong></td>
<td>Tesla HW3 (36 TOPS) and HW4 (50 TOPS)</td>
<td>NVIDIA DRIVE AGX Thor delivers up to <strong>1,000 INT8 TOPS / 2,000 FP4 TFLOPS</strong> per SoC; <a href="https://developer.nvidia.com/drive/agx" title="NVIDIA DRIVE AGX Thor specifications">[1]</a> Tesla taped out AI5 in April 2026, a chip Musk has described as up to <strong>10× more powerful than AI4</strong>, with volume production expected around mid-2027 <a href="https://electrek.co/2026/04/15/tesla-ai5-chip-taped-out-musk-ai6-dojo3/" title="Electrek: Tesla taped out AI5 chip">[2]</a></td>
</tr>
<tr>
<td><strong>Tesla fleet &amp; robotaxis</strong></td>
<td>Cybercab concept unveiled (Oct 2024); ~6.3M cumulative deliveries by mid-2024 <a href="https://insideevs.com/news/725736/tesla-production-deliveries-graphed-2024q2/" title="InsideEVs: Tesla deliveries graphed through Q2 2024">[3]</a></td>
<td><strong>~10.2M</strong> cumulative deliveries through Q3 2026; <a href="https://sqmagazine.co.uk/tesla-statistics/" title="Tesla 2026 delivery statistics">[4]</a> paid Cybercab rides launched in Austin in Sept 2026, <a href="https://en.wikipedia.org/wiki/Tesla_Cybercab" title="Tesla Cybercab launch overview">[5]</a> still on (modified) AI4 hardware <a href="https://electrek.co/2026/04/15/tesla-ai5-chip-taped-out-musk-ai6-dojo3/" title="Electrek: Cybercab launches on AI4">[2]</a></td>
</tr>
<tr>
<td><strong>Waymo scale</strong></td>
<td>3 U.S. cities (Phoenix, SF, LA)</td>
<td><strong>15 U.S. cities</strong>, <strong>7,000+</strong> vehicles, <strong>7M+ miles/week</strong>, and <strong>925,000+ weekly rides</strong> <a href="https://waymo.com/blog/2026/12/2026-year-in-review/" title="Waymo: From 5 cities to 15, How Waymo scaled in 2026">[6]</a></td>
</tr>
<tr>
<td><strong>Global ADAS adoption</strong></td>
<td>~54M vehicles with some automation worldwide</td>
<td>~Half of new cars in 2025 shipped with L2; overall ADAS/autonomy penetration reached <strong>66% in 2025</strong> (projected 94% by 2035) <a href="https://www.gminsights.com/industry-analysis/autonomous-vehicle-market" title="GM Insights autonomous vehicle market report">[7]</a> <a href="https://counterpointresearch.com/en/insights/Global-ADAS-Penetration-to-Reach-94-Percent-by-2035" title="Counterpoint Research ADAS penetration forecast">[8]</a></td>
</tr>
<tr>
<td><strong>Data center energy backdrop</strong></td>
<td>General cloud/edge comparison</td>
<td>IEA estimates data centers used <strong>~415 TWh in 2024</strong> and projects <strong>~945 TWh by 2030</strong>; <a href="https://www.mdpi.com/2032-6653/17/11/576" title="Rajashekara, WEVJ Nov 2026, Autonomous Electric Vehicles as Mobile Data Centers">[9]</a> Level 4 stacks draw <strong>450–1,200 W</strong> (750 W reference) <a href="https://www.mdpi.com/2032-6653/17/11/576" title="Rajashekara, WEVJ Nov 2026">[9]</a></td>
</tr>
</tbody>
</table></div>

Two things stand out in those numbers. First, chip efficiency improved roughly tenfold in three NVIDIA generations—from Xavier (~1 TOPS/W) to Orin (~5 TOPS/W) to Thor (&gt;10 TOPS/W)—yet a full Level 4 stack still draws **450–1,200 W**, which suggests the gains are going into heavier autonomy workloads rather than lower power. <a href="https://www.mdpi.com/2032-6653/17/11/576" title="Rajashekara, WEVJ Nov 2026">[9]</a> Second, the newest vehicle platforms carry hundreds to thousands of TOPS each, and that compute still sits idle for most of the day.

## Catching up on what happened in industry

Once I updated the numbers, I wanted to see whether anyone else had picked up the thread over the last two years.

**In industry, the idea got louder—but stayed on slides.** In our 2024 draft, we cited a brief remark Elon Musk made at Tesla’s 2024 Shareholder Meeting. On the **Q3 2025 earnings call (October 2025)**, he came back to it much more explicitly, proposing a “giant distributed inference fleet” of 100 million “bored” Tesla vehicles contributing roughly 1 kW each (**100 GW of distributed inference**), with power conversion and cooling already built in. <a href="https://www.tomshardware.com/tech-industry/elon-musk-says-idling-tesla-cars-could-create-massive-100-million-vehicle-strong-computer-for-ai-bored-vehicles-could-offer-100-gigawatts-of-distributed-compute-power" title="Tom's Hardware on Tesla Q3 2025 distributed inference fleet">[10]</a> A couple of weeks later, at the November 2025 shareholder meeting, he went further and suggested owners could be paid around **$100–200 a month** to let Tesla run inference on their cars. <a href="https://seekingalpha.com/news/4519438-elon-musk-sees-paying-tesla-owners-to-create-massive-shared-ai-inference-capacity" title="Seeking Alpha: Elon Musk sees paying Tesla owners to create massive shared AI inference capacity">[11]</a> As of late 2026, though, I’m not aware of any automaker that has actually shipped an owner-facing compute-rental program.

## How I’d reframe the idea today

Looking back at our 2024 paper with two years of distance, I think we pitched the idea too broadly. Treating consumer driveways as a generic cloud or distributed training cluster was never the strongest angle. With next-generation vehicle chips approaching or exceeding 1,000 TOPS and real robotaxi fleets on the road, the version of this idea that actually makes sense is much more focused:

- **Robotaxi depots as micro-data centers.** In 2024, I mostly pictured private cars sitting at home. With 7,000+ Waymo vehicles across 15 cities and Cybercabs now carrying paying riders, **managed charging depots** are a far cleaner starting point. A depot brings dozens or hundreds of identical vehicles together under a single owner, with predictable off-peak downtime and existing power infrastructure—and, unlike a home driveway, it’s a place where an operator could actually provision fast local networking. That sidesteps much of the trust, heterogeneity, and residential-network headaches of consumer cars.
- **Hyper-local multimodal edge.** Even outside depots, once cars ship with Thor- or AI5-class chips, a cluster of parked vehicles at a stadium, airport, or hospital would have enough local horsepower to serve real-time video analytics, spatial/AR rendering, or local multimodal assistants without backhauling raw streams to a distant cloud region.

### Which ML workloads actually fit?

Because **network bandwidth is the biggest limiting factor**—even in a depot, vehicles aren’t wired together with datacenter InfiniBand or NVLink—this setup only works for ML workloads with a **high compute-to-communication ratio** that can run independently on a single car:

- **Batch inference, simulation, and synthetic evaluation.** Workloads where a small payload goes in (a scenario seed, prompt batch, or evaluation config), the vehicle spends seconds or minutes running local rollouts or scoring, and only compact metrics or outputs come back.
- **Single-node serving of small-to-medium models.** Lightweight vision, language, or multimodal models (and task-specific adapters) that fit comfortably inside one vehicle’s memory without needing cross-car tensor parallelism.
- **Workloads where the data is already local.** When the inputs come from nearby cameras, sensors, or users—at a venue, transit hub, or depot—processing them on parked vehicles avoids shipping heavy video streams over the WAN in the first place.

Tightly coupled distributed training, giant frontier models sharded across nodes, or data-heavy pipelines that constantly move terabytes over the network are a poor fit—at least as long as vehicles only talk over wireless links.

### A more radical idea: wiring parked robotaxis together

That bandwidth wall leads to a much bolder possibility. When robotaxis are parked in the same depot—resting, waiting, or charging—they are already sitting in fixed bays, many of them plugged in to charge. What if those stalls also connected vehicles with **high-speed physical data cables**?

Once parked cars are wired together instead of relying on Wi-Fi or cellular, a lot changes:

- **Cross-car model parallelism.** A model too large for a single vehicle’s memory could be sharded across a row of parked cars, turning a charging lane into a unified inference or fine-tuning cluster.
- **Tightly coupled training and synchronization.** Coordinated workloads that fail over wireless links—like synchronized gradient updates, overnight fleet fine-tuning, or multi-node simulations—suddenly become viable.
- **Fast weight and log movement.** Distributing new model checkpoints across a depot or offloading data happens over wired links rather than saturating local wireless spectrum.

## What still makes this hard

At the same time, two years of watching AI infrastructure scale have made me much more realistic about why this hasn’t happened yet:

- **Network bandwidth and memory walls.** Bandwidth is arguably the hardest constraint. Data centers pair HBM with ultra-fast interconnects (NVLink, InfiniBand) so hundreds of accelerators act like one machine. Vehicle computers are sized for single-car perception—Tesla’s HW4, for example, has **16 GB of memory per chip** (Tesla has announced a 32 GB-per-chip refresh for 2027) <a href="https://en.wikipedia.org/wiki/Tesla_Autopilot_hardware" title="Wikipedia: Tesla Autopilot hardware">[12]</a>—and Wi-Fi or cellular links are orders of magnitude slower than datacenter fabrics. Even with physical cables in a depot, you still face automotive-grade connector durability, automated docking wear, and a cluster topology that constantly changes as cars drive in and out.
- **Thermal wear and local grid strain.** Power and cooling inside a parked car are not “free.” Running 500–1,000 W of compute while stationary adds thermal cycling to automotive silicon rated for 10+ years of harsh operation, and still pulls electricity from local feeders and substations already strained by EV charging.
- **Safety-critical isolation and liability.** Unlike a laptop or cloud VM, a vehicle’s compute stack runs ASIL-D safety-critical driving software. Background workloads cannot risk thermal throttling, memory corruption, or storage wear that compromises the next trip.
- **The “idle PC” economic test.** Hundreds of millions of consumer PCs and gaming GPUs already sit idle every night, yet distributed compute rentals never displaced cloud data centers. For individual car owners, the payout after electricity, wear, and connectivity costs may be modest—which is another reason **managed robotaxi depots** and **OEM-internal fleet workloads** look far more viable than an open marketplace for private driveways.

I’m glad I dusted this one off. Even if consumer driveways never turn into AWS, the convergence of thousand-TOPS vehicle silicon and growing robotaxi depots makes the micro-data center angle feel much closer to real systems engineering than it did two years ago.

## Acknowledgments

Thanks to my advisor Feng Qian for his guidance and feedback on the original 2024 position paper (*On-wheel Compute Powerhouses: The Future of Assisted Driving Vehicles*).
