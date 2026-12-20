# Mohak Gupta · `lukiod`

**I build agent systems that ship real code, not demos.** Pipelines that find a bug, patch it, test it and land it — plus the ML infrastructure and debugger tooling that keeps them honest.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/lukiod/lukiod/main/assets/banner-dark.svg">
    <img src="https://raw.githubusercontent.com/lukiod/lukiod/main/assets/banner-light.svg" alt="Terminal banner for Mohak Gupta: agent systems, ML infrastructure, CUDA; merged work in NVIDIA, Microsoft, Google, tenstorrent, Automattic, Livepeer, BasedHardware" width="720">
  </picture>
</p>

**Shipped to** [NVIDIA](https://github.com/search?q=org%3ANVIDIA%20author%3Alukiod%20is%3Apr%20is%3Amerged&type=pullrequests) · [Microsoft](https://github.com/search?q=org%3AMicrosoft%20author%3Alukiod%20is%3Apr%20is%3Amerged&type=pullrequests) · [Google](https://github.com/search?q=org%3AGoogle%20author%3Alukiod%20is%3Apr%20is%3Amerged&type=pullrequests) · [tenstorrent](https://github.com/search?q=org%3Atenstorrent%20author%3Alukiod%20is%3Apr%20is%3Amerged&type=pullrequests) · [Automattic](https://github.com/search?q=org%3AAutomattic%20author%3Alukiod%20is%3Apr%20is%3Amerged&type=pullrequests) · [Livepeer](https://github.com/search?q=org%3Alivepeer%20author%3Alukiod%20is%3Apr%20is%3Amerged&type=pullrequests) · [BasedHardware](https://github.com/search?q=org%3ABasedHardware%20author%3Alukiod%20is%3Apr%20is%3Amerged&type=pullrequests)

<sub>Each link is a live search of my merged PRs in that org — the claim is one click from proof.</sub>

**Areas** agent pipelines · LLM tooling · inference and CUDA scheduling · PyTorch · MLOps · federated learning · zero-knowledge proofs · explainability · Python · Rust · TypeScript

## Featured work

- **[CudaMgr](https://github.com/cudamgr/cudamgr)** — nvm for CUDA: install, pin and switch toolkit versions without root; one SHA256-verified Rust binary for Windows and Linux · [cudamgr.github.io](https://cudamgr.github.io)
- **[CodeConclave](https://github.com/lukiod/CodeConclave)** — agent-ready multi-language editor: live syntax highlighting, intelligent completion, debugging
- **[dispatch-voice](https://github.com/lukiod/dispatch-voice)** — after-hours voice intake for service businesses; every call sealed in a verifiable audit trail
- **[DeepFake-Detection](https://github.com/lukiod/DeepFake-Detection)** — ResNeXt + LSTM pipeline for detecting manipulated video

## Open source

<sub>Every merged PR, all of it — public repos only, rebuilt from the GitHub API by the workflow in this repo.</sub>

<!-- MERGED-PRS:START -->
**61 merged PRs** into **30 repositories** outside my own projects · 2025 → 2026

<details open>
<summary><b>2026</b> — 51 merged PRs</summary>

| Merged | Repo | What it was |
|:--|:--|:--|
| Dec 2 | [NVIDIA/cuml](https://github.com/NVIDIA/cuml/pull/8634) | Allow single-class targets in StratifiedKFold |
| Dec 2 | [NVIDIA/cuml](https://github.com/NVIDIA/cuml/pull/8629) | Route nested set_params to child estimators in ColumnTransformer |
| Nov 30 | [NVIDIA/cuml](https://github.com/NVIDIA/cuml/pull/8689) | Fix KBinsDiscretizer per-feature n_bins validation |
| Nov 29 | [pegasi-ai/reins](https://github.com/pegasi-ai/reins/pull/78) | Add scan check: detect ClawHavoc IOC patterns |
| Nov 29 | [pegasi-ai/reins](https://github.com/pegasi-ai/reins/pull/79) | Fix malformed keywords array in package.json |
| Oct 20 | [google/polymorphicDSL](https://github.com/google/polymorphicDSL/pull/149) | Fix TAG lexer rule to allow a parenthesized value suffix |
| Oct 18 | [livepeer/explorer](https://github.com/livepeer/explorer/pull/773) | fix: prefer configured RPC override over Infura |
| Oct 18 | [livepeer/explorer](https://github.com/livepeer/explorer/pull/772) | fix: guard getOrchestrators against a null current round |
| Sep 25 | [microsoft/PyRIT](https://github.com/microsoft/PyRIT/pull/2777) | MAINT: Fix JUnit result publication condition and add raw artifact upload |
| Sep 22 | [microsoft/pyright](https://github.com/microsoft/pyright/pull/11791) | Fix class-scope PEP 695 type alias resolution under postponed annotations |
| Sep 22 | [NVIDIA/TensorRT-Model-Connect](https://github.com/NVIDIA/TensorRT-Model-Connect/pull/1391) | fix(bark): check the multinomial device query before sizing the launch |
| Sep 22 | [NVIDIA/TensorRT-Model-Connect](https://github.com/NVIDIA/TensorRT-Model-Connect/pull/1394) | fix(lance): report a bailed out VL test body as a skip, not a pass |
| Sep 21 | [BasedHardware/omi](https://github.com/BasedHardware/omi/pull/13998) | ci(manifest): run the ShipBob create_wro disambiguation suite |
| Sep 17 | [BasedHardware/omi](https://github.com/BasedHardware/omi/pull/14188) | fix(hive-app): refuse an ambiguous target when creating a task |
| Sep 16 | [BasedHardware/omi](https://github.com/BasedHardware/omi/pull/13865) | fix(ms365): read tool parameters from the flat body the Omi backend sends |
| Sep 16 | [BasedHardware/omi](https://github.com/BasedHardware/omi/pull/13867) | fix(twitter-chat-tools): keep max_results inside each X endpoint's range |
| Sep 16 | [BasedHardware/omi](https://github.com/BasedHardware/omi/pull/13861) | fix(google-calendar): emit usable event ids from list_events and create_event |
| Sep 16 | [BasedHardware/omi](https://github.com/BasedHardware/omi/pull/14177) | fix(slack-app): post only to an unambiguous channel |
| Sep 16 | [BasedHardware/omi](https://github.com/BasedHardware/omi/pull/14186) | fix(linear-app): refuse an ambiguous status name instead of picking the first match |
| Sep 15 | [BasedHardware/omi](https://github.com/BasedHardware/omi/pull/13863) | fix(notion): emit usable page, database and entry ids from the listing tools |
| Sep 15 | [BasedHardware/omi](https://github.com/BasedHardware/omi/pull/13973) | fix(coingecko-app): accept null optional tool parameters as defaults |
| Sep 15 | [BasedHardware/omi](https://github.com/BasedHardware/omi/pull/13975) | fix(app-tools): send only the arguments the model supplied to app tools |
| Sep 14 | [NVIDIA/TensorRT-Model-Connect](https://github.com/NVIDIA/TensorRT-Model-Connect/pull/1233) | fix(t5): check cudaMalloc status for cross-attention and encoder mask buffers |
| Sep 14 | [NVIDIA/TensorRT-Model-Connect](https://github.com/NVIDIA/TensorRT-Model-Connect/pull/1234) | fix(marian): check cudaMalloc status for cross-attention and encoder mask buffers |
| Sep 14 | [NVIDIA/TensorRT-Model-Connect](https://github.com/NVIDIA/TensorRT-Model-Connect/pull/1232) | fix(m2m_100): check cudaMalloc status for cross-attention buffers |
| Sep 11 | [tinyhumansai/openhuman](https://github.com/tinyhumansai/openhuman/pull/5305) | Fall back to CIM when wmic is unavailable |
| Sep 9 | [NVIDIA/gpu-driver-container](https://github.com/NVIDIA/gpu-driver-container/pull/986) | Guard unzboot copy by arch in ocp_dtk_entrypoint, amd64 doesn't have the binary |
| Sep 9 | [NVIDIA/TensorRT-Model-Connect](https://github.com/NVIDIA/TensorRT-Model-Connect/pull/1201) | fix(bark): check cudaMalloc status before committing sampler capacity |
| Sep 9 | [NVIDIA/TensorRT-Model-Connect](https://github.com/NVIDIA/TensorRT-Model-Connect/pull/1222) | fix(bart): check cudaMalloc status for cross-attention buffers |
| Sep 9 | [NVIDIA/TensorRT-Model-Connect](https://github.com/NVIDIA/TensorRT-Model-Connect/pull/1223) | fix(whisper): check cudaMalloc status for cross-attention buffers |
| Sep 1 | [microsoft/fluentui](https://github.com/microsoft/fluentui/pull/36639) | fix(react-utilities): add loading to img element property whitelist |
| Aug 31 | [microsoft/apm](https://github.com/microsoft/apm/pull/2686) | fix: resolve the admin policy dir's ProgramData from the environment |
| Aug 30 | [microsoft/vcpkg](https://github.com/microsoft/vcpkg/pull/53660) | [libaio] fix broken download source |
| Aug 30 | [microsoft/apm](https://github.com/microsoft/apm/pull/2685) | fix: load_frontmatter decodes utf-8-sig so a BOM does not hide the fence |
| Aug 29 | [HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor/pull/741) | Create auth secret and token files with owner-only permissions |
| Aug 26 | [NVIDIA/TensorRT-Model-Connect](https://github.com/NVIDIA/TensorRT-Model-Connect/pull/981) | fix(cli): unify kv-cache-size byte parser between CLI and benchmark |
| Aug 25 | [tenstorrent/whisper](https://github.com/tenstorrent/whisper/pull/50) | Do not let MXR disable pointer masking in M-mode |
| Aug 24 | [tenstorrent/tt-installer](https://github.com/tenstorrent/tt-installer/pull/157) | fix(installer): disable firmware updates by default in container mode |
| Aug 23 | [microsoft/apm](https://github.com/microsoft/apm/pull/2643) | fix(audit): allow local Claude-skill deps to omit apm.yml |
| Aug 22 | [NVIDIA/TensorRT-Model-Connect](https://github.com/NVIDIA/TensorRT-Model-Connect/pull/982) | Parse family import scanning with ast instead of regex |
| Aug 19 | [NVIDIA/cudf-spark](https://github.com/NVIDIA/cudf-spark/pull/15682) | Remove inert InMemoryTableScanExec allowances in cache_test.py [databricks] |
| Aug 18 | [griddynamics/rosetta](https://github.com/griddynamics/rosetta/pull/294) | Remove dead _validate_topic function |
| Aug 14 | [DeusData/codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp/pull/1521) | test: cover wrong JSON types in the MCP robustness layer |
| Aug 13 | [bkuan001/halo-record](https://github.com/bkuan001/halo-record/pull/8) | Fix chain verification propagating a stale self-declared hash after a break |
| Aug 13 | [HKUDS/Vibe-Trading](https://github.com/HKUDS/Vibe-Trading/pull/1086) | fix(onboard): create .env.partial with owner only permissions |
| Aug 11 | [yzhao062/awesome-auditable-ai](https://github.com/yzhao062/awesome-auditable-ai/pull/8) | Standards: add the tamper-evident log and attestation primitives |
| Aug 6 | [cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute/pull/8828) | chore(quality): add an RTL layout ratchet |
| Aug 4 | [usestrix/strix](https://github.com/usestrix/strix/pull/945) | Create credential files with owner-only permissions |
| Jul 31 | [DeusData/codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp/pull/1313) | fix(graph-ui): rank Accept-Language by q instead of substring match |
| Jul 26 | [Automattic/harper](https://github.com/Automattic/harper/pull/3884) | test: pin phrasal-verb handling of "rollback" and "comeback" (#3239) |
| Feb 24 | [wespreadjam/jam-discord-bot](https://github.com/wespreadjam/jam-discord-bot/pull/7) | feat: native github PR webhook announcements and user tagging |

</details>

<details>
<summary><b>2025</b> — 10 merged PRs</summary>

| Merged | Repo | What it was |
|:--|:--|:--|
| Mar 28 | [Aadesh998/ECG-Beat-Classification](https://github.com/Aadesh998/ECG-Beat-Classification/pull/2) | Revert "add more papers" |
| Mar 22 | [Aadesh998/ECG-Beat-Classification](https://github.com/Aadesh998/ECG-Beat-Classification/pull/1) | add more papers |
| Jan 24 | [code-a2z/jarvis](https://github.com/code-a2z/jarvis/pull/276) | dog |
| Jan 15 | [UTSAVS26/PyVerse](https://github.com/UTSAVS26/PyVerse/pull/1155) | added my leporsy detection project which was build using VIT |
| Jan 14 | [code-a2z/jarvis](https://github.com/code-a2z/jarvis/pull/262) | Added Support for segment anything model |
| Jan 14 | [CowTheGreat/Real-Time-Audio-Recorder-and-Transcriber-using-Whisper-AI](https://github.com/CowTheGreat/Real-Time-Audio-Recorder-and-Transcriber-using-Whisper-AI/pull/65) | directly from the text file rather than the box |
| Jan 13 | [CowTheGreat/Real-Time-Audio-Recorder-and-Transcriber-using-Whisper-AI](https://github.com/CowTheGreat/Real-Time-Audio-Recorder-and-Transcriber-using-Whisper-AI/pull/61) | added confidence to different file |
| Jan 13 | [CowTheGreat/Real-Time-Audio-Recorder-and-Transcriber-using-Whisper-AI](https://github.com/CowTheGreat/Real-Time-Audio-Recorder-and-Transcriber-using-Whisper-AI/pull/60) | added confidence score to it |
| Jan 12 | [CowTheGreat/Real-Time-Audio-Recorder-and-Transcriber-using-Whisper-AI](https://github.com/CowTheGreat/Real-Time-Audio-Recorder-and-Transcriber-using-Whisper-AI/pull/57) | added support for drag n drop |
| Jan 12 | [CowTheGreat/Real-Time-Audio-Recorder-and-Transcriber-using-Whisper-AI](https://github.com/CowTheGreat/Real-Time-Audio-Recorder-and-Transcriber-using-Whisper-AI/pull/50) | Emotion Detection in Speech #40 |

</details>
<!-- MERGED-PRS:END -->

## Background

* Backend and automation infrastructure for a data-driven marketing platform → real recurring revenue
* Cerebras Fellowship → paper to deployable product on Cerebras hardware
* Deep Learning Research Intern, IIT Roorkee → SegFormer and CFAN work, 82% mIoU
* AI Intern, Golden Bird Healthcare → multimodal clinical documentation system, 82% Dice score
* Zerobase Startup School (top 20, Korea) · Google for Startups x Antler

---

[![Follow Mohak Gupta on GitHub](https://img.shields.io/github/followers/lukiod?label=Follow&style=social)](https://github.com/lukiod)
[![Mohak Gupta on LinkedIn](https://img.shields.io/badge/LinkedIn-3572A5?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/gupta-mohak)

<sub>No stats cards, no streak counters — the PR table above is the record. Refreshed on the 1st of each month.</sub>
