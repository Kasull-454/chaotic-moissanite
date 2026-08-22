<div align="center">
  <h1 align="center">Chaotic-Blackbird</h2>
  <p align="center">COPR repo compiled for x86_64-v4<br>Goodies from CachyOS ported to Fedora 44 , 43 and Rawhide, highly optimized for modern CPUs</p>
</div>

Fork of the `gh4rib/copr-linux-cachyos` repository, extended with packages I need that require recompilation for **x86_64-v4** and **x86_64v3**  microarchitecture to achieve the highest possible performance for selected compute-intensive software, while fully respecting the CachyOS philosophy brought over to Fedora:
- **x86_64-v4**: performance-optimized packages that are fully optimized for the latest CPUs have a specific build, identified by the suffix *-v4* or *-avx*.
- **x86_64-v3**: the remaining packages in the repository.

>**WARNING:**
>
>Packages in this repository are compiled for **v4** or **v3** microarchitectures, and will **NOT WORK** on CPUs that lack the required hardware support, triggering an *"illegal instruction"* error or a system crash:
>* **x86-64-v4 variants (`-v4` / `-avx` suffix):** require native support for AVX-512 instructions (**AVX512F*, **AVX512BW**, **AVX512CD**, **AVX512DQ**, **AVX512VL** — roughly Intel 11th Gen *Rocket Lake*, *Ice Lake*, Xeon Scalable, and AMD *Zen 4* / *Zen 5* CPUs and newer). Installing these kernels or packages on hardware lacking AVX-512 (v2 or v3 microarchitectures) will cause a *kernel panic* on boot.
>* **x86-64-v3 packages:** require support for v3 line instructions: **AVX**, **AVX2**, **FMA**, **BMI1**, **BMI2**, **MOVBE**, and **LZCNT** (roughly Intel 4th Gen *Haswell* / AMD *Zen 1* CPUs and newer).
>
>If you are using older hardware (*v1* or *v2*), do not install these packages and use standard Fedora repositories instead.

>NOTE: This repository may also contain generic or architecture-independent packages (neither v3 nor v4), such as KDE plasmoids, simply to avoid creating and maintaining additional separate COPR repositories.

| Requirement / Package | AVX packages (x86_64-v4) | Base packages (x86_64v3) |
| --- | --- | --- |
| **Naming Convention** | Suffix `-v4` / `-avx` (e.g., `kernel-v4`) | Standard (e.g., `kernel`) |
| **Microarchitecture** | x86-64-v4 | x86-64-v3 |
| **Instruction Set** | AVX-512 (F, BW, CD, DQ, VL) | AVX, AVX2, FMA, BMI1/2, MOVBE, LZCNT |
| **Compatible CPUs** | CPUs with native AVX-512 support | Intel 4th Gen (Haswell)+ / AMD Zen 1+ |

The repo name is, of course, inspired by the famous *american toy* of the Cold War to come out of Lockheed Martin's *Skunk Works* in the '60s, the [SR-71 Blackbird](https://en.wikipedia.org/wiki/Lockheed_SR-71_Blackbird), known precisely for its extreme performance, and from the [Chaotic-AUR](https://aur.chaotic.cx/) repository for Arch Linux.

---
> **NOTICE REGARDING CREDITS AND PACKAGE AUTHORSHIP**
>
> The work in this repository consists primarily of collecting, adapting, and maintaining existing .spec files, in order to enable a single COPR for all the packages I use that are not present in the standard Fedora repositories and to avoid most dependency conflicts. Only a portion of them was created directly by me from scratch.<br>The authorship of the packages and the original .spec files belongs to their respective authors and upstream projects, to whom I extend my sincere thanks for their contributions.For a complete list of credits, sources, and individual attributions, please refer to the ATTRIBUTION.md file.


