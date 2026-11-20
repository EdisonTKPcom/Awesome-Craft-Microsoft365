#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    lic = r[3] if len(r) > 3 and r[3] else "none"
    if lic.lower() in ("not specified", "unknown"):
        lic = "none"
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": lic,
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-20"
ACTIVE_SINCE = "2026-10-21"

RELATED_ALL = [
    ('Awesome Craft', 'Awesome-Craft', 'A curated list of open-source, self-hostable alternatives to popular SaaS tools.'),
    ('Awesome Craft 3DPrinting', 'Awesome-Craft-3DPrinting', 'A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.'),
    ('Awesome Craft Agents', 'Awesome-Craft-Agents', 'A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.'),
    ('Awesome Craft AI', 'Awesome-Craft-AI', 'A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.'),
    ('Awesome Craft Azure', 'Awesome-Craft-Azure', 'A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.'),
    ('Awesome Craft BSC', 'Awesome-Craft-BSC', 'A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.'),
    ('Awesome Craft CodeGen', 'Awesome-Craft-CodeGen', 'A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.'),
    ('Awesome Craft Copilot', 'Awesome-Craft-Copilot', 'A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.'),
    ('Awesome Craft Creative', 'Awesome-Craft-Creative', 'A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.'),
    ('Awesome Craft CUDA', 'Awesome-Craft-CUDA', 'A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.'),
    ('Awesome Craft Cybersecurity', 'Awesome-Craft-Cybersecurity', 'A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.'),
    ('Awesome Craft DeepSeek', 'Awesome-Craft-DeepSeek', 'A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.'),
    ('Awesome Craft DesignSystem', 'Awesome-Craft-DesignSystem', 'A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.'),
    ('Awesome Craft DevOps', 'Awesome-Craft-DevOps', 'A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.'),
    ('Awesome Craft DNA', 'Awesome-Craft-DNA', 'A curated list of open-source tools for DNA, genomics and synthetic biology.'),
    ('Awesome Craft Dynamics365', 'Awesome-Craft-Dynamics365', 'A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.'),
    ('Awesome Craft Ethereum', 'Awesome-Craft-Ethereum', 'A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.'),
    ('Awesome Craft EV', 'Awesome-Craft-EV', 'A curated list of open-source software and hardware for electric vehicles and charging.'),
    ('Awesome Craft Gemini', 'Awesome-Craft-Gemini', 'A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.'),
    ('Awesome Craft GitHub', 'Awesome-Craft-GitHub', 'A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.'),
    ('Awesome Craft GTA6', 'Awesome-Craft-GTA6', 'A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.'),
    ('Awesome Craft Hardware', 'Awesome-Craft-Hardware', 'A curated list of open-source tools for PCB, FPGA, ASIC and chip design.'),
    ('Awesome Craft Hyperliquid', 'Awesome-Craft-Hyperliquid', 'A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.'),
    ('Awesome Craft ImageGen', 'Awesome-Craft-ImageGen', 'A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.'),
    ('Awesome Craft Jarvis', 'Awesome-Craft-Jarvis', 'A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.'),
    ('Awesome Craft macOS', 'Awesome-Craft-macOS', 'A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.'),
    ('Awesome Craft Malaysia', 'Awesome-Craft-Malaysia', 'A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.'),
    ('Awesome Craft Mars', 'Awesome-Craft-Mars', 'A curated list of open-source tools and open data for Mars missions and settlement planning.'),
    ('Awesome Craft Microsoft365', 'Awesome-Craft-Microsoft365', 'A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.'),
    ('Awesome Craft Neuro', 'Awesome-Craft-Neuro', 'A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.'),
    ('Awesome Craft Robotics', 'Awesome-Craft-Robotics', 'A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.'),
    ('Awesome Craft Salesforce', 'Awesome-Craft-Salesforce', 'A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.'),
    ('Awesome Craft SAP', 'Awesome-Craft-SAP', 'A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.'),
    ('Awesome Craft SecondBrain', 'Awesome-Craft-SecondBrain', 'A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.'),
    ('Awesome Craft Solana', 'Awesome-Craft-Solana', 'A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.'),
    ('Awesome Craft Space', 'Awesome-Craft-Space', 'A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.'),
    ('Awesome Craft Starlink', 'Awesome-Craft-Starlink', 'A curated list of open-source tools for Starlink and other LEO satellite internet systems.'),
    ('Awesome Craft Steam', 'Awesome-Craft-Steam', 'A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.'),
    ('Awesome Craft Video', 'Awesome-Craft-Video', 'A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.'),
    ('Awesome Craft VideoGen', 'Awesome-Craft-VideoGen', 'A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.'),
    ('Awesome Craft Web3', 'Awesome-Craft-Web3', 'A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.'),
]

TITLE = "Awesome Craft Microsoft365"
SLUG = "Awesome-Craft-Microsoft365"
TAGLINE = "A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources."
SVG = "craft-microsoft365.svg"
SVG_ALT = "Pixel-art dusk workshop with a graph of linked records, document tiles and a script bench, labelled CRAFT M365"
LEAD = (
    "Microsoft 365, Exchange Online, SharePoint Online, Teams and Outlook are proprietary cloud services, "
    "and most of the tools here need a paid Microsoft 365 tenant to talk to those APIs. This list covers "
    "open-source tooling: official Microsoft Graph SDKs and the Graph CLI, Patterns and Practices (PnP) "
    "libraries, SharePoint Framework samples and tools, Office add-in tooling, Entra and Exchange admin "
    "and reporting tools, and security-assessment projects. Microsoft 365 Copilot tooling, including the "
    "Microsoft 365 Agents Toolkit, Graph connectors, Teams agent SDKs and Copilot samples, is listed in "
    "Awesome Craft Copilot. The CLI for Microsoft 365 and PnP PowerShell are listed there under Related "
    "frameworks and predecessors. Power Platform, Dataverse and Dynamics 365 admin tools are listed in "
    "Awesome Craft Dynamics365. GitHub Copilot and gh tooling are listed in Awesome Craft GitHub. "
    "Phishing kits and token-theft tools aimed at other people's tenants are not listed. "
    "Security-assessment and attack tools that target tenants are flagged as authorized testing only. "
    "Every GitHub entry below was checked on 2026-11-20."
)
LICENCE_NOTE = (
    "Read each project licence before you use it with a Microsoft 365 tenant. Mixed-licence repositories, "
    "non-OSI licences and tools that need a paid tenant are flagged in the entry text."
)

INTRO = {
    "Microsoft Graph SDKs and CLIs": (
        "Official Microsoft Graph SDKs are generated with Kiota. They call Microsoft Graph, which needs "
        "a Microsoft Entra app registration and, for most workloads, a Microsoft 365 tenant.\n"
    ),
    "PnP libraries and SharePoint Framework": (
        "The CLI for Microsoft 365 and PnP PowerShell are listed in Awesome Craft Copilot, under Related "
        "frameworks and predecessors. PnP Framework and PnPjs also cover site provisioning and migration "
        "scenarios that commercial backup products often handle as closed-source tools.\n"
    ),
    "Outlook and Office add-in tooling": (
        "Office Add-in samples and the Microsoft 365 Agents Toolkit, including Teams Toolkit and the Teams "
        "SDKs, are listed in Awesome Craft Copilot. The older Yeoman generator for Teams is no longer the "
        "current official starting point; use the Agents Toolkit there.\n"
    ),
    "Exchange, Entra and tenant admin": (
        "These tools administer or report on Exchange, Entra ID and Microsoft 365 tenants you already have "
        "access to. They need a tenant and, in most cases, administrative consent.\n"
    ),
    "Security assessment and authorized testing": (
        "Use the offensive and post-exploitation tools below only on tenants you are authorised to test.\n"
    ),
}

C = [
    (
        "Microsoft Graph SDKs and CLIs",
        None,
        [
            (
                "Kiota",
                "microsoft/kiota",
                "An open-source command-line tool and language-agnostic HTTP client code generator, used to generate official Microsoft Graph SDKs from OpenAPI descriptions",
            ),
            (
                "Microsoft Graph CLI",
                "microsoftgraph/msgraph-cli",
                "A command-line client for Microsoft Graph, built on .NET, that runs on any operating system and shell. This repository is archived. This snapshot last saw a push on 2025-06-11",
            ),
            (
                "Microsoft Graph Explorer",
                "microsoftgraph/microsoft-graph-explorer-v4",
                "The source for the Graph Explorer developer tool that lets you explore Microsoft Graph APIs, including request history, method search and sample queries",
            ),
            (
                "Microsoft Graph metadata",
                "microsoftgraph/msgraph-metadata",
                "Metadata documents, OpenAPI descriptions and CSDL files used to generate Microsoft Graph client SDKs, snippets and Postman collections, plus validation tools for those artefacts",
            ),
            (
                "Microsoft Graph SDK for .NET",
                "microsoftgraph/msgraph-sdk-dotnet",
                "The official Microsoft Graph client library for .NET. GitHub reports no standard SPDX licence; an MIT licence file is in the tree",
            ),
            (
                "Microsoft Graph SDK for Go",
                "microsoftgraph/msgraph-sdk-go",
                "The official Microsoft Graph client library for Go, generated with Kiota",
            ),
            (
                "Microsoft Graph SDK for Java",
                "microsoftgraph/msgraph-sdk-java",
                "The official Microsoft Graph client library for Java, generated with Kiota",
            ),
            (
                "Microsoft Graph SDK for JavaScript",
                "microsoftgraph/msgraph-sdk-javascript",
                "A lightweight Microsoft Graph client library for JavaScript, for use on the server and in the browser",
            ),
            (
                "Microsoft Graph SDK for PHP",
                "microsoftgraph/msgraph-sdk-php",
                "The official Microsoft Graph client library for PHP. GitHub reports no standard SPDX licence; an MIT licence file is in the tree",
            ),
            (
                "Microsoft Graph SDK for PowerShell",
                "microsoftgraph/msgraph-sdk-powershell",
                "The official Microsoft Graph PowerShell SDK. GitHub reports no standard SPDX licence; an MIT licence file is in the tree",
            ),
            (
                "Microsoft Graph SDK for Python",
                "microsoftgraph/msgraph-sdk-python",
                "The official Microsoft Graph client library for Python, generated with Kiota",
            ),
            (
                "Microsoft Graph SDK for Ruby",
                "microsoftgraph/msgraph-sdk-ruby",
                "The official Microsoft Graph client library for Ruby, generated with Kiota. This repository is archived. This snapshot last saw a push on 2025-05-12",
            ),
            (
                "Microsoft Graph SDK for TypeScript",
                "microsoftgraph/msgraph-sdk-typescript",
                "The official Microsoft Graph client library for TypeScript, generated with Kiota",
            ),
            (
                "Microsoft Graph Toolkit",
                "microsoftgraph/microsoft-graph-toolkit",
                "Authentication providers and web components for Microsoft Graph. This repository is archived. GitHub reports no standard SPDX licence; an MIT licence file is in the tree, and the licence notes that Office UI Fabric assets are subject to a separate assets licence",
            ),
            (
                "Office 365 REST Python Client",
                "vgrem/Office365-REST-Python-Client",
                "A Python library for Microsoft 365 and Microsoft Graph, including SharePoint, OneDrive, Outlook, Teams and Planner clients",
            ),
            (
                "Python O365",
                "O365/python-o365",
                "A Python library for interacting with Microsoft Graph and the Office 365 API",
            ),
        ],
    ),
    (
        "PnP libraries and SharePoint Framework",
        None,
        [
            (
                "CLI for Microsoft 365 deploy action",
                "pnp/action-cli-deploy",
                "A GitHub Action that deploys applications to Microsoft 365 with the CLI for Microsoft 365, including SharePoint Framework solutions, applications and solution packages. This snapshot last saw a push on 2026-04-23",
            ),
            (
                "CLI for Microsoft 365 login action",
                "pnp/action-cli-login",
                "A GitHub Action that signs the CLI for Microsoft 365 in to a tenant, so later workflow steps can run authenticated commands. This snapshot last saw a push on 2026-04-23",
            ),
            (
                "PnP Core SDK",
                "pnp/pnpcore",
                "The PnP Core SDK, a .NET software development kit designed to work against Microsoft 365 and Microsoft Graph for developers building apps or websites",
            ),
            (
                "PnP Framework",
                "pnp/pnpframework",
                "A .NET library that targets Microsoft 365, with extensions for existing SDKs, connectors, and provision, transform and other utilities used after connecting to a tenant",
            ),
            (
                "PnP Modern Search",
                "microsoft-search/pnp-modern-search",
                "A SharePoint Framework solution that provides flexible, reusable search-driven web parts for SharePoint Online modern pages. GitHub reports no standard SPDX licence; an MIT licence file is in the tree",
            ),
            (
                "PnP Script Samples",
                "pnp/script-samples",
                "A collection of community-contributed scripts that automate Microsoft 365, using the CLI for Microsoft 365, PnP PowerShell, Graph SDK PowerShell, SharePoint REST or Teams Developer Platform PowerShell",
            ),
            (
                "PnPjs",
                "pnp/pnpjs",
                "A reusable TypeScript library for consuming SharePoint and Microsoft Graph APIs, with a fluent interface. GitHub reports no standard SPDX licence; an MIT licence file is in the tree",
            ),
            (
                "SharePoint Framework ACE samples",
                "pnp/sp-dev-fx-aces",
                "Community samples of SharePoint Framework Adaptive Card Extensions, including Viva Connections cards",
            ),
            (
                "SharePoint Framework community solutions",
                "pnp/sp-dev-solutions",
                "Complete, end-to-end community solutions built with the SharePoint Framework. GitHub reports no standard SPDX licence; an MIT licence file is in the tree",
            ),
            (
                "SharePoint Framework controls for React",
                "pnp/sp-dev-fx-controls-react",
                "Reusable React controls that can be used in SharePoint Framework solutions",
            ),
            (
                "SharePoint Framework Docker images",
                "pnp/docker-spfx",
                "Docker images for SharePoint Framework development, published for current and older SPFx versions and also usable as a GitHub Action",
            ),
            (
                "SharePoint Framework extensions samples",
                "pnp/sp-dev-fx-extensions",
                "Community samples of SharePoint Framework extensions, including application customisers, field customisers and command sets",
            ),
            (
                "SharePoint Framework property controls",
                "pnp/sp-dev-fx-property-controls",
                "Reusable property-pane controls for SharePoint Framework solutions",
            ),
            (
                "SharePoint Framework Toolkit",
                "pnp/vscode-viva",
                "A Visual Studio Code extension, also called the SharePoint Framework Toolkit, for creating and managing SharePoint Framework solutions on a tenant, including the actions used during the development flow",
            ),
            (
                "SharePoint Framework web part samples",
                "pnp/sp-dev-fx-webparts",
                "Community samples of SharePoint Framework web parts, Teams tabs, personal apps and app pages",
            ),
            (
                "SharePoint REST Proxy",
                "koltyakov/sp-rest-proxy",
                "A Node.js local REST proxy, Express middleware and embedded module for talking to SharePoint APIs, including SharePoint Online and on-premises, from a developer workstation",
            ),
            (
                "SPFx Fast Serve",
                "s-KaiNet/spfx-fast-serve",
                "A command-line tool that speeds up SharePoint Framework debug serve with Webpack HMR and a drop-in serve implementation. This snapshot last saw a push on 2025-06-11",
            ),
            (
                "SPFx Yeoman generator",
                "pnp/generator-spfx",
                "A Yeoman generator that extends the official Microsoft SharePoint Framework generator, with additional project templates and community tooling. This snapshot last saw a push on 2024-10-15",
            ),
        ],
    ),
    (
        "Outlook and Office add-in tooling",
        None,
        [
            (
                "Excel Custom Functions",
                "OfficeDev/Excel-Custom-Functions",
                "A template and kit for creating an Excel custom-functions add-in, with a unified manifest, custom functions and a task pane. GitHub reports no standard SPDX licence; an MIT licence file is in the tree",
            ),
            (
                "Office Add-in Scripts",
                "OfficeDev/Office-Addin-Scripts",
                "A collection of command-line tools and npm packages for developing Office Add-ins, including a development-certificate helper, a debugging toolkit, a licensing CLI, a manifest validation library and a dev-settings CLI",
            ),
            (
                "Office.js",
                "OfficeDev/office-js",
                "The official Office JavaScript API library typings and releases used by Office Add-ins. GitHub reports no standard SPDX licence; the licence file is Microsoft Software License Terms for the Office.js API library, which is not an OSI licence",
            ),
            (
                "Office.js snippets",
                "OfficeDev/office-js-snippets",
                "A collection of Office.js code samples, used by Script Lab and other Office Add-in developer tools. GitHub reports no licence file",
            ),
            (
                "Script Lab",
                "OfficeDev/script-lab",
                "A tool for exploring, writing and running Office.js snippets in Excel, Word, PowerPoint and Outlook, from a task pane inside Office. This repository is archived. This snapshot last saw a push on 2025-03-14",
            ),
            (
                "Yeoman generator for Office",
                "OfficeDev/generator-office",
                "A Yeoman generator for scaffolding Microsoft Office Add-in projects",
            ),
        ],
    ),
    (
        "Exchange, Entra and tenant admin",
        None,
        [
            (
                "CSS Exchange",
                "microsoft/CSS-Exchange",
                "Exchange Server support tools and scripts from Microsoft Customer Support Services, including health checks, configuration and troubleshooting scripts. Several scripts target Exchange Server and need an Exchange organisation you are authorised to administer",
            ),
            (
                "Entra PowerShell",
                "microsoftgraph/entra-powershell",
                "The Microsoft Entra PowerShell module, a scenario-driven command-line interface for administering Microsoft Entra ID, built on the Microsoft Graph API",
            ),
            (
                "Graph X-Ray",
                "merill/graphxray",
                "A browser extension that shows the Microsoft Graph API calls made while you use Microsoft admin portals such as Entra and Intune, so you can turn a portal action into a script. The licence file is AGPL-3.0",
            ),
            (
                "Microsoft 365 Defender hunting queries",
                "microsoft/Microsoft-365-Defender-Hunting-Queries",
                "Sample queries for Advanced hunting in Microsoft 365 Defender. This repository is archived. This snapshot last saw a push on 2022-02-17",
            ),
            (
                "Microsoft 365 DSC",
                "Microsoft365DSC/Microsoft365DSC",
                "A PowerShell Desired State Configuration module that manages, configures, extracts and monitors a Microsoft 365 tenant configuration, covering services such as Exchange Online, SharePoint Online, Teams and Entra ID. A tenant and appropriate admin consent are required",
            ),
            (
                "Microsoft Identity Tools",
                "AzureAD/MSIdentityTools",
                "A PowerShell module with tools for more complex Microsoft identity administration scenarios that go beyond the Microsoft Graph PowerShell SDK alone. This repository is archived",
            ),
        ],
    ),
    (
        "Security assessment and authorized testing",
        None,
        [
            (
                "AADInternals",
                "Gerenios/AADInternals",
                "A PowerShell module for administering and assessing Azure AD and Office 365, including reconnaissance and configuration functions. Authorized testing only: use it only on tenants you are authorised to test. This snapshot last saw a push on 2025-09-30",
            ),
            (
                "GraphRunner",
                "dafthack/GraphRunner",
                "A post-exploitation toolset for interacting with the Microsoft Graph API after you already have access to a tenant. Authorized testing only: use it only on tenants you are authorised to test. This snapshot last saw a push on 2026-04-09",
            ),
            (
                "Maester",
                "maester365/maester",
                "A test automation framework that monitors a Microsoft 365 and Entra security configuration, with tests you can run as unit tests in a CI/CD pipeline. A tenant you are authorised to assess is required",
            ),
            (
                "Monkey365",
                "silverhack/monkey365",
                "An open-source security assessment tool for Microsoft 365, Azure and Microsoft Entra ID, designed to help security teams review tenant configuration. A tenant you are authorised to assess is required",
            ),
            (
                "ROADtools",
                "dirkjanm/ROADtools",
                "A collection of Azure AD and Entra tools for offensive and defensive security purposes, including a library, a GUI and a reconnaissance framework. Authorized testing only: use it only on tenants you are authorised to test",
            ),
            (
                "ScubaGear",
                "cisagov/ScubaGear",
                "An assessment tool from CISA that verifies a Microsoft 365 tenant configuration against the Secure Cloud Business Applications (SCuBA) Secure Configuration Baselines. A tenant you are authorised to assess is required. The licence file is CC0-1.0",
            ),
        ],
    ),
    (
        "Learning and documentation",
        None,
        [
            (
                "Microsoft 365 docs",
                "MicrosoftDocs/microsoft-365-docs",
                "The source for official Microsoft 365 product documentation published on Microsoft Learn. The licence file is CC-BY-4.0",
            ),
            (
                "Microsoft Graph docs contributions",
                "microsoftgraph/microsoft-graph-docs-contrib",
                "The contributor repository for official Microsoft Graph API documentation, including REST reference, change notices, permissions and tutorials. The licence file is CC-BY-4.0",
            ),
            (
                "Office 365 for IT Pros scripts",
                "12Knocksinna/Office365itpros",
                "PowerShell examples used in the Office 365 for IT Pros materials and in articles on office365itpros.com and practical365.com",
            ),
            (
                "Office docs PowerShell",
                "MicrosoftDocs/office-docs-powershell",
                "The source for official PowerShell documentation for Microsoft 365, Office and related products, published on Microsoft Learn. The licence file is CC-BY-4.0",
            ),
        ],
    ),
]

RELATED = [item for item in RELATED_ALL if item[1] != SLUG]

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)


def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# {TITLE} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> {TAGLINE}

<img src="assets/{SVG}" alt="{SVG_ALT}" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/{SLUG}?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/{SLUG}/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/{SLUG}?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/{SLUG}/commits/main)

</div>

{LEAD}

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + LICENCE_NOTE
    + "\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    f"[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/{SLUG}&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/{SLUG}&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
