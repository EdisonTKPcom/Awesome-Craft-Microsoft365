<div align="center">

# Awesome Craft Microsoft365 [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.

<img src="assets/craft-microsoft365.svg" alt="Pixel-art dusk workshop with a graph of linked records, document tiles and a script bench, labelled CRAFT M365" width="100%">

![Tools](https://img.shields.io/badge/tools-56-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-6-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-46.2k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Microsoft365?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Microsoft365?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365/commits/main)

</div>

Microsoft 365, Exchange Online, SharePoint Online, Teams and Outlook are proprietary cloud services, and most of the tools here need a paid Microsoft 365 tenant to talk to those APIs. This list covers open-source tooling: official Microsoft Graph SDKs and the Graph CLI, Patterns and Practices (PnP) libraries, SharePoint Framework samples and tools, Office add-in tooling, Entra and Exchange admin and reporting tools, and security-assessment projects. Microsoft 365 Copilot tooling, including the Microsoft 365 Agents Toolkit, Graph connectors, Teams agent SDKs and Copilot samples, is listed in Awesome Craft Copilot. The CLI for Microsoft 365 and PnP PowerShell are listed there under Related frameworks and predecessors. Power Platform, Dataverse and Dynamics 365 admin tools are listed in Awesome Craft Dynamics365. GitHub Copilot and gh tooling are listed in Awesome Craft GitHub. Phishing kits and token-theft tools aimed at other people's tenants are not listed. Security-assessment and attack tools that target tenants are flagged as authorized testing only. Every GitHub entry below was checked on 2026-11-20.

## Contents

- [Dashboard](#dashboard)
- [Microsoft Graph SDKs and CLIs](#microsoft-graph-sdks-and-clis)
- [PnP libraries and SharePoint Framework](#pnp-libraries-and-sharepoint-framework)
- [Outlook and Office add-in tooling](#outlook-and-office-add-in-tooling)
- [Exchange, Entra and tenant admin](#exchange-entra-and-tenant-admin)
- [Security assessment and authorized testing](#security-assessment-and-authorized-testing)
- [Learning and documentation](#learning-and-documentation)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">56</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">6</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">46.2k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">19.6k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">37/56</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">12</span></h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-20. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-20. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-20. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">46.2k</span>) and combined forks (<span class="ev-est">19.6k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (56 of 56 entries for stars, 56 of 56 for forks).
- Pushed in the last 30 days (<span class="ev-est">37/56</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-21. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>Kiota</b></td><td>Microsoft Graph SDKs and CLIs</td><td align="right"><span class="ev-fact">3.8k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>ScubaGear</b></td><td>Security assessment and authorized testing</td><td align="right"><span class="ev-fact">2.8k</span></td><td><code>███████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>ROADtools</b></td><td>Security assessment and authorized testing</td><td align="right"><span class="ev-fact">2.8k</span></td><td><code>██████████████</code></td></tr>
<tr><td align="center">4</td><td><b>Microsoft 365 DSC</b></td><td>Exchange, Entra and tenant admin</td><td align="right"><span class="ev-fact">2.5k</span></td><td><code>█████████████</code></td></tr>
<tr><td align="center">5</td><td><b>SharePoint Framework web part samples</b></td><td>PnP libraries and SharePoint Framework</td><td align="right"><span class="ev-fact">2.3k</span></td><td><code>████████████</code></td></tr>
<tr><td align="center">6</td><td><b>Microsoft 365 Defender hunting queries</b></td><td>Exchange, Entra and tenant admin</td><td align="right"><span class="ev-fact">2.1k</span></td><td><code>███████████</code></td></tr>
<tr><td align="center">7</td><td><b>Python O365</b></td><td>Microsoft Graph SDKs and CLIs</td><td align="right"><span class="ev-fact">1.9k</span></td><td><code>██████████</code></td></tr>
<tr><td align="center">8</td><td><b>Office 365 for IT Pros scripts</b></td><td>Learning and documentation</td><td align="right"><span class="ev-fact">1.8k</span></td><td><code>█████████</code></td></tr>
<tr><td align="center">9</td><td><b>Office 365 REST Python Client</b></td><td>Microsoft Graph SDKs and CLIs</td><td align="right"><span class="ev-fact">1.7k</span></td><td><code>█████████</code></td></tr>
<tr><td align="center">10</td><td><b>AADInternals</b></td><td>Security assessment and authorized testing</td><td align="right"><span class="ev-fact">1.7k</span></td><td><code>█████████</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Microsoft Graph SDKs and CLIs" : 13921
    "PnP libraries and SharePoint Framework" : 7463
    "Outlook and Office add-in tooling" : 3328
    "Exchange, Entra and tenant admin" : 6435
    "Security assessment and authorized testing" : 11212
    "Learning and documentation" : 3822
```

### Licences

![MIT](https://img.shields.io/badge/MIT-39-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-9-64748b?style=flat-square) ![CC-BY-4.0](https://img.shields.io/badge/CC--BY--4.0-3-64748b?style=flat-square) ![Apache-2.0](https://img.shields.io/badge/Apache--2.0-2-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-1-64748b?style=flat-square) ![AGPL-3.0](https://img.shields.io/badge/AGPL--3.0-1-64748b?style=flat-square) ![CC0-1.0](https://img.shields.io/badge/CC0--1.0-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it with a Microsoft 365 tenant. Mixed-licence repositories, non-OSI licences and tools that need a paid tenant are flagged in the entry text.

## Microsoft Graph SDKs and CLIs

Official Microsoft Graph SDKs are generated with Kiota. They call Microsoft Graph, which needs a Microsoft Entra app registration and, for most workloads, a Microsoft 365 tenant.

- [Kiota](https://github.com/microsoft/kiota) - An open-source command-line tool and language-agnostic HTTP client code generator, used to generate official Microsoft Graph SDKs from OpenAPI descriptions. ![Stars](https://img.shields.io/github/stars/microsoft/kiota?style=flat-square&label=%E2%AD%90)
- [Microsoft Graph CLI](https://github.com/microsoftgraph/msgraph-cli) - A command-line client for Microsoft Graph, built on .NET, that runs on any operating system and shell. This repository is archived. This snapshot last saw a push on 2025-06-11. ![Stars](https://img.shields.io/github/stars/microsoftgraph/msgraph-cli?style=flat-square&label=%E2%AD%90)
- [Microsoft Graph Explorer](https://github.com/microsoftgraph/microsoft-graph-explorer-v4) - The source for the Graph Explorer developer tool that lets you explore Microsoft Graph APIs, including request history, method search and sample queries. ![Stars](https://img.shields.io/github/stars/microsoftgraph/microsoft-graph-explorer-v4?style=flat-square&label=%E2%AD%90)
- [Microsoft Graph metadata](https://github.com/microsoftgraph/msgraph-metadata) - Metadata documents, OpenAPI descriptions and CSDL files used to generate Microsoft Graph client SDKs, snippets and Postman collections, plus validation tools for those artefacts. ![Stars](https://img.shields.io/github/stars/microsoftgraph/msgraph-metadata?style=flat-square&label=%E2%AD%90)
- [Microsoft Graph SDK for .NET](https://github.com/microsoftgraph/msgraph-sdk-dotnet) - The official Microsoft Graph client library for .NET. GitHub reports no standard SPDX licence; an MIT licence file is in the tree. ![Stars](https://img.shields.io/github/stars/microsoftgraph/msgraph-sdk-dotnet?style=flat-square&label=%E2%AD%90)
- [Microsoft Graph SDK for Go](https://github.com/microsoftgraph/msgraph-sdk-go) - The official Microsoft Graph client library for Go, generated with Kiota. ![Stars](https://img.shields.io/github/stars/microsoftgraph/msgraph-sdk-go?style=flat-square&label=%E2%AD%90)
- [Microsoft Graph SDK for Java](https://github.com/microsoftgraph/msgraph-sdk-java) - The official Microsoft Graph client library for Java, generated with Kiota. ![Stars](https://img.shields.io/github/stars/microsoftgraph/msgraph-sdk-java?style=flat-square&label=%E2%AD%90)
- [Microsoft Graph SDK for JavaScript](https://github.com/microsoftgraph/msgraph-sdk-javascript) - A lightweight Microsoft Graph client library for JavaScript, for use on the server and in the browser. ![Stars](https://img.shields.io/github/stars/microsoftgraph/msgraph-sdk-javascript?style=flat-square&label=%E2%AD%90)
- [Microsoft Graph SDK for PHP](https://github.com/microsoftgraph/msgraph-sdk-php) - The official Microsoft Graph client library for PHP. GitHub reports no standard SPDX licence; an MIT licence file is in the tree. ![Stars](https://img.shields.io/github/stars/microsoftgraph/msgraph-sdk-php?style=flat-square&label=%E2%AD%90)
- [Microsoft Graph SDK for PowerShell](https://github.com/microsoftgraph/msgraph-sdk-powershell) - The official Microsoft Graph PowerShell SDK. GitHub reports no standard SPDX licence; an MIT licence file is in the tree. ![Stars](https://img.shields.io/github/stars/microsoftgraph/msgraph-sdk-powershell?style=flat-square&label=%E2%AD%90)
- [Microsoft Graph SDK for Python](https://github.com/microsoftgraph/msgraph-sdk-python) - The official Microsoft Graph client library for Python, generated with Kiota. ![Stars](https://img.shields.io/github/stars/microsoftgraph/msgraph-sdk-python?style=flat-square&label=%E2%AD%90)
- [Microsoft Graph SDK for Ruby](https://github.com/microsoftgraph/msgraph-sdk-ruby) - The official Microsoft Graph client library for Ruby, generated with Kiota. This repository is archived. This snapshot last saw a push on 2025-05-12. ![Stars](https://img.shields.io/github/stars/microsoftgraph/msgraph-sdk-ruby?style=flat-square&label=%E2%AD%90)
- [Microsoft Graph SDK for TypeScript](https://github.com/microsoftgraph/msgraph-sdk-typescript) - The official Microsoft Graph client library for TypeScript, generated with Kiota. ![Stars](https://img.shields.io/github/stars/microsoftgraph/msgraph-sdk-typescript?style=flat-square&label=%E2%AD%90)
- [Microsoft Graph Toolkit](https://github.com/microsoftgraph/microsoft-graph-toolkit) - Authentication providers and web components for Microsoft Graph. This repository is archived. GitHub reports no standard SPDX licence; an MIT licence file is in the tree, and the licence notes that Office UI Fabric assets are subject to a separate assets licence. ![Stars](https://img.shields.io/github/stars/microsoftgraph/microsoft-graph-toolkit?style=flat-square&label=%E2%AD%90)
- [Office 365 REST Python Client](https://github.com/vgrem/Office365-REST-Python-Client) - A Python library for Microsoft 365 and Microsoft Graph, including SharePoint, OneDrive, Outlook, Teams and Planner clients. ![Stars](https://img.shields.io/github/stars/vgrem/Office365-REST-Python-Client?style=flat-square&label=%E2%AD%90)
- [Python O365](https://github.com/O365/python-o365) - A Python library for interacting with Microsoft Graph and the Office 365 API. ![Stars](https://img.shields.io/github/stars/O365/python-o365?style=flat-square&label=%E2%AD%90)

## PnP libraries and SharePoint Framework

The CLI for Microsoft 365 and PnP PowerShell are listed in Awesome Craft Copilot, under Related frameworks and predecessors. PnP Framework and PnPjs also cover site provisioning and migration scenarios that commercial backup products often handle as closed-source tools.

- [CLI for Microsoft 365 deploy action](https://github.com/pnp/action-cli-deploy) - A GitHub Action that deploys applications to Microsoft 365 with the CLI for Microsoft 365, including SharePoint Framework solutions, applications and solution packages. This snapshot last saw a push on 2026-04-23. ![Stars](https://img.shields.io/github/stars/pnp/action-cli-deploy?style=flat-square&label=%E2%AD%90)
- [CLI for Microsoft 365 login action](https://github.com/pnp/action-cli-login) - A GitHub Action that signs the CLI for Microsoft 365 in to a tenant, so later workflow steps can run authenticated commands. This snapshot last saw a push on 2026-04-23. ![Stars](https://img.shields.io/github/stars/pnp/action-cli-login?style=flat-square&label=%E2%AD%90)
- [PnP Core SDK](https://github.com/pnp/pnpcore) - The PnP Core SDK, a .NET software development kit designed to work against Microsoft 365 and Microsoft Graph for developers building apps or websites. ![Stars](https://img.shields.io/github/stars/pnp/pnpcore?style=flat-square&label=%E2%AD%90)
- [PnP Framework](https://github.com/pnp/pnpframework) - A .NET library that targets Microsoft 365, with extensions for existing SDKs, connectors, and provision, transform and other utilities used after connecting to a tenant. ![Stars](https://img.shields.io/github/stars/pnp/pnpframework?style=flat-square&label=%E2%AD%90)
- [PnP Modern Search](https://github.com/microsoft-search/pnp-modern-search) - A SharePoint Framework solution that provides flexible, reusable search-driven web parts for SharePoint Online modern pages. GitHub reports no standard SPDX licence; an MIT licence file is in the tree. ![Stars](https://img.shields.io/github/stars/microsoft-search/pnp-modern-search?style=flat-square&label=%E2%AD%90)
- [PnP Script Samples](https://github.com/pnp/script-samples) - A collection of community-contributed scripts that automate Microsoft 365, using the CLI for Microsoft 365, PnP PowerShell, Graph SDK PowerShell, SharePoint REST or Teams Developer Platform PowerShell. ![Stars](https://img.shields.io/github/stars/pnp/script-samples?style=flat-square&label=%E2%AD%90)
- [PnPjs](https://github.com/pnp/pnpjs) - A reusable TypeScript library for consuming SharePoint and Microsoft Graph APIs, with a fluent interface. GitHub reports no standard SPDX licence; an MIT licence file is in the tree. ![Stars](https://img.shields.io/github/stars/pnp/pnpjs?style=flat-square&label=%E2%AD%90)
- [SharePoint Framework ACE samples](https://github.com/pnp/sp-dev-fx-aces) - Community samples of SharePoint Framework Adaptive Card Extensions, including Viva Connections cards. ![Stars](https://img.shields.io/github/stars/pnp/sp-dev-fx-aces?style=flat-square&label=%E2%AD%90)
- [SharePoint Framework community solutions](https://github.com/pnp/sp-dev-solutions) - Complete, end-to-end community solutions built with the SharePoint Framework. GitHub reports no standard SPDX licence; an MIT licence file is in the tree. ![Stars](https://img.shields.io/github/stars/pnp/sp-dev-solutions?style=flat-square&label=%E2%AD%90)
- [SharePoint Framework controls for React](https://github.com/pnp/sp-dev-fx-controls-react) - Reusable React controls that can be used in SharePoint Framework solutions. ![Stars](https://img.shields.io/github/stars/pnp/sp-dev-fx-controls-react?style=flat-square&label=%E2%AD%90)
- [SharePoint Framework Docker images](https://github.com/pnp/docker-spfx) - Docker images for SharePoint Framework development, published for current and older SPFx versions and also usable as a GitHub Action. ![Stars](https://img.shields.io/github/stars/pnp/docker-spfx?style=flat-square&label=%E2%AD%90)
- [SharePoint Framework extensions samples](https://github.com/pnp/sp-dev-fx-extensions) - Community samples of SharePoint Framework extensions, including application customisers, field customisers and command sets. ![Stars](https://img.shields.io/github/stars/pnp/sp-dev-fx-extensions?style=flat-square&label=%E2%AD%90)
- [SharePoint Framework property controls](https://github.com/pnp/sp-dev-fx-property-controls) - Reusable property-pane controls for SharePoint Framework solutions. ![Stars](https://img.shields.io/github/stars/pnp/sp-dev-fx-property-controls?style=flat-square&label=%E2%AD%90)
- [SharePoint Framework Toolkit](https://github.com/pnp/vscode-viva) - A Visual Studio Code extension, also called the SharePoint Framework Toolkit, for creating and managing SharePoint Framework solutions on a tenant, including the actions used during the development flow. ![Stars](https://img.shields.io/github/stars/pnp/vscode-viva?style=flat-square&label=%E2%AD%90)
- [SharePoint Framework web part samples](https://github.com/pnp/sp-dev-fx-webparts) - Community samples of SharePoint Framework web parts, Teams tabs, personal apps and app pages. ![Stars](https://img.shields.io/github/stars/pnp/sp-dev-fx-webparts?style=flat-square&label=%E2%AD%90)
- [SharePoint REST Proxy](https://github.com/koltyakov/sp-rest-proxy) - A Node.js local REST proxy, Express middleware and embedded module for talking to SharePoint APIs, including SharePoint Online and on-premises, from a developer workstation. ![Stars](https://img.shields.io/github/stars/koltyakov/sp-rest-proxy?style=flat-square&label=%E2%AD%90)
- [SPFx Fast Serve](https://github.com/s-KaiNet/spfx-fast-serve) - A command-line tool that speeds up SharePoint Framework debug serve with Webpack HMR and a drop-in serve implementation. This snapshot last saw a push on 2025-06-11. ![Stars](https://img.shields.io/github/stars/s-KaiNet/spfx-fast-serve?style=flat-square&label=%E2%AD%90)
- [SPFx Yeoman generator](https://github.com/pnp/generator-spfx) - A Yeoman generator that extends the official Microsoft SharePoint Framework generator, with additional project templates and community tooling. This snapshot last saw a push on 2024-10-15. ![Stars](https://img.shields.io/github/stars/pnp/generator-spfx?style=flat-square&label=%E2%AD%90)

## Outlook and Office add-in tooling

Office Add-in samples and the Microsoft 365 Agents Toolkit, including Teams Toolkit and the Teams SDKs, are listed in Awesome Craft Copilot. The older Yeoman generator for Teams is no longer the current official starting point; use the Agents Toolkit there.

- [Excel Custom Functions](https://github.com/OfficeDev/Excel-Custom-Functions) - A template and kit for creating an Excel custom-functions add-in, with a unified manifest, custom functions and a task pane. GitHub reports no standard SPDX licence; an MIT licence file is in the tree. ![Stars](https://img.shields.io/github/stars/OfficeDev/Excel-Custom-Functions?style=flat-square&label=%E2%AD%90)
- [Office Add-in Scripts](https://github.com/OfficeDev/Office-Addin-Scripts) - A collection of command-line tools and npm packages for developing Office Add-ins, including a development-certificate helper, a debugging toolkit, a licensing CLI, a manifest validation library and a dev-settings CLI. ![Stars](https://img.shields.io/github/stars/OfficeDev/Office-Addin-Scripts?style=flat-square&label=%E2%AD%90)
- [Office.js](https://github.com/OfficeDev/office-js) - The official Office JavaScript API library typings and releases used by Office Add-ins. GitHub reports no standard SPDX licence; the licence file is Microsoft Software License Terms for the Office.js API library, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/OfficeDev/office-js?style=flat-square&label=%E2%AD%90)
- [Office.js snippets](https://github.com/OfficeDev/office-js-snippets) - A collection of Office.js code samples, used by Script Lab and other Office Add-in developer tools. GitHub reports no licence file. ![Stars](https://img.shields.io/github/stars/OfficeDev/office-js-snippets?style=flat-square&label=%E2%AD%90)
- [Script Lab](https://github.com/OfficeDev/script-lab) - A tool for exploring, writing and running Office.js snippets in Excel, Word, PowerPoint and Outlook, from a task pane inside Office. This repository is archived. This snapshot last saw a push on 2025-03-14. ![Stars](https://img.shields.io/github/stars/OfficeDev/script-lab?style=flat-square&label=%E2%AD%90)
- [Yeoman generator for Office](https://github.com/OfficeDev/generator-office) - A Yeoman generator for scaffolding Microsoft Office Add-in projects. ![Stars](https://img.shields.io/github/stars/OfficeDev/generator-office?style=flat-square&label=%E2%AD%90)

## Exchange, Entra and tenant admin

These tools administer or report on Exchange, Entra ID and Microsoft 365 tenants you already have access to. They need a tenant and, in most cases, administrative consent.

- [CSS Exchange](https://github.com/microsoft/CSS-Exchange) - Exchange Server support tools and scripts from Microsoft Customer Support Services, including health checks, configuration and troubleshooting scripts. Several scripts target Exchange Server and need an Exchange organisation you are authorised to administer. ![Stars](https://img.shields.io/github/stars/microsoft/CSS-Exchange?style=flat-square&label=%E2%AD%90)
- [Entra PowerShell](https://github.com/microsoftgraph/entra-powershell) - The Microsoft Entra PowerShell module, a scenario-driven command-line interface for administering Microsoft Entra ID, built on the Microsoft Graph API. ![Stars](https://img.shields.io/github/stars/microsoftgraph/entra-powershell?style=flat-square&label=%E2%AD%90)
- [Graph X-Ray](https://github.com/merill/graphxray) - A browser extension that shows the Microsoft Graph API calls made while you use Microsoft admin portals such as Entra and Intune, so you can turn a portal action into a script. The licence file is AGPL-3.0. ![Stars](https://img.shields.io/github/stars/merill/graphxray?style=flat-square&label=%E2%AD%90)
- [Microsoft 365 Defender hunting queries](https://github.com/microsoft/Microsoft-365-Defender-Hunting-Queries) - Sample queries for Advanced hunting in Microsoft 365 Defender. This repository is archived. This snapshot last saw a push on 2022-02-17. ![Stars](https://img.shields.io/github/stars/microsoft/Microsoft-365-Defender-Hunting-Queries?style=flat-square&label=%E2%AD%90)
- [Microsoft 365 DSC](https://github.com/Microsoft365DSC/Microsoft365DSC) - A PowerShell Desired State Configuration module that manages, configures, extracts and monitors a Microsoft 365 tenant configuration, covering services such as Exchange Online, SharePoint Online, Teams and Entra ID. A tenant and appropriate admin consent are required. ![Stars](https://img.shields.io/github/stars/Microsoft365DSC/Microsoft365DSC?style=flat-square&label=%E2%AD%90)
- [Microsoft Identity Tools](https://github.com/AzureAD/MSIdentityTools) - A PowerShell module with tools for more complex Microsoft identity administration scenarios that go beyond the Microsoft Graph PowerShell SDK alone. This repository is archived. ![Stars](https://img.shields.io/github/stars/AzureAD/MSIdentityTools?style=flat-square&label=%E2%AD%90)

## Security assessment and authorized testing

Use the offensive and post-exploitation tools below only on tenants you are authorised to test.

- [AADInternals](https://github.com/Gerenios/AADInternals) - A PowerShell module for administering and assessing Azure AD and Office 365, including reconnaissance and configuration functions. Authorized testing only: use it only on tenants you are authorised to test. This snapshot last saw a push on 2025-09-30. ![Stars](https://img.shields.io/github/stars/Gerenios/AADInternals?style=flat-square&label=%E2%AD%90)
- [GraphRunner](https://github.com/dafthack/GraphRunner) - A post-exploitation toolset for interacting with the Microsoft Graph API after you already have access to a tenant. Authorized testing only: use it only on tenants you are authorised to test. This snapshot last saw a push on 2026-04-09. ![Stars](https://img.shields.io/github/stars/dafthack/GraphRunner?style=flat-square&label=%E2%AD%90)
- [Maester](https://github.com/maester365/maester) - A test automation framework that monitors a Microsoft 365 and Entra security configuration, with tests you can run as unit tests in a CI/CD pipeline. A tenant you are authorised to assess is required. ![Stars](https://img.shields.io/github/stars/maester365/maester?style=flat-square&label=%E2%AD%90)
- [Monkey365](https://github.com/silverhack/monkey365) - An open-source security assessment tool for Microsoft 365, Azure and Microsoft Entra ID, designed to help security teams review tenant configuration. A tenant you are authorised to assess is required. ![Stars](https://img.shields.io/github/stars/silverhack/monkey365?style=flat-square&label=%E2%AD%90)
- [ROADtools](https://github.com/dirkjanm/ROADtools) - A collection of Azure AD and Entra tools for offensive and defensive security purposes, including a library, a GUI and a reconnaissance framework. Authorized testing only: use it only on tenants you are authorised to test. ![Stars](https://img.shields.io/github/stars/dirkjanm/ROADtools?style=flat-square&label=%E2%AD%90)
- [ScubaGear](https://github.com/cisagov/ScubaGear) - An assessment tool from CISA that verifies a Microsoft 365 tenant configuration against the Secure Cloud Business Applications (SCuBA) Secure Configuration Baselines. A tenant you are authorised to assess is required. The licence file is CC0-1.0. ![Stars](https://img.shields.io/github/stars/cisagov/ScubaGear?style=flat-square&label=%E2%AD%90)

## Learning and documentation

- [Microsoft 365 docs](https://github.com/MicrosoftDocs/microsoft-365-docs) - The source for official Microsoft 365 product documentation published on Microsoft Learn. The licence file is CC-BY-4.0. ![Stars](https://img.shields.io/github/stars/MicrosoftDocs/microsoft-365-docs?style=flat-square&label=%E2%AD%90)
- [Microsoft Graph docs contributions](https://github.com/microsoftgraph/microsoft-graph-docs-contrib) - The contributor repository for official Microsoft Graph API documentation, including REST reference, change notices, permissions and tutorials. The licence file is CC-BY-4.0. ![Stars](https://img.shields.io/github/stars/microsoftgraph/microsoft-graph-docs-contrib?style=flat-square&label=%E2%AD%90)
- [Office 365 for IT Pros scripts](https://github.com/12Knocksinna/Office365itpros) - PowerShell examples used in the Office 365 for IT Pros materials and in articles on office365itpros.com and practical365.com. ![Stars](https://img.shields.io/github/stars/12Knocksinna/Office365itpros?style=flat-square&label=%E2%AD%90)
- [Office docs PowerShell](https://github.com/MicrosoftDocs/office-docs-powershell) - The source for official PowerShell documentation for Microsoft 365, Office and related products, published on Microsoft Learn. The licence file is CC-BY-4.0. ![Stars](https://img.shields.io/github/stars/MicrosoftDocs/office-docs-powershell?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Microsoft365&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Microsoft365&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
