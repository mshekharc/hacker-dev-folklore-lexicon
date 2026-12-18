# The Hacker & Developer Folklore Lexicon

> Slang, in-jokes, war-room shorthand, and insider culture — the words engineers and security researchers actually use in tech talks, incident bridges, CTF rooms, and Slack channels. This is the **folklore layer**, not the textbook glossary: almost every entry is a joke that compresses a hard-won engineering or security truth. That's the "ha ha only serious" principle, and it's why insiders use these as shorthand and outsiders miss the meaning.

**~300 terms across 21 sections.** Curated for flavor over completeness — origin stories and usage notes included wherever they carry the taste. Sourced from the Jargon File / New Hacker's Dictionary, Wikipedia, the original papers and posts that coined the newer terms, MITRE/red-team field guides, DEF CON lore, SRE postmortem culture, and dev-culture writeups.

---

## Table of Contents

1. [Developer Self-Deprecation & Workflow Humor](#1-developer-self-deprecation--workflow-humor)
2. [War-Room / Incident / Ops Slang](#2-war-room--incident--ops-slang)
3. [The "Laws," "Considered Harmful," and Meme-Jokes Genre](#3-the-laws-considered-harmful-and-meme-jokes-genre)
4. [Greybeard / Jargon File Lingo](#4-greybeard--jargon-file-lingo)
5. [Offensive Security: Pwnage & Operational Slang](#5-offensive-security-pwnage--operational-slang)
6. [DEF CON, CTF & Conference Culture](#6-def-con-ctf--conference-culture)
7. [Disclosure Drama & Bug Bounty Culture](#7-disclosure-drama--bug-bounty-culture)
8. [Threat-Actor & APT Folklore](#8-threat-actor--apt-folklore)
9. [Malware & Exploit-Dev Culture](#9-malware--exploit-dev-culture)
10. [Social Engineering & Physical Tradecraft](#10-social-engineering--physical-tradecraft)
11. [The Named-Laws Comedy Canon](#11-the-named-laws-comedy-canon)
12. [The Sacred Acronyms](#12-the-sacred-acronyms)
13. [Anti-Patterns With Funny Names](#13-anti-patterns-with-funny-names)
14. [More Greybeard Gems](#14-more-greybeard-gems)
15. [Ops & SRE Folklore Memes](#15-ops--sre-folklore-memes)
16. [Red-Team Operator Slang, Expanded](#16-red-team-operator-slang-expanded)
17. [Infosec Mottos & Memes](#17-infosec-mottos--memes)
18. [Hacker Hardware & Gadget Culture](#18-hacker-hardware--gadget-culture)
19. [AI & LLM-Era Folklore](#19-ai--llm-era-folklore)
20. [Version Control & Code-Review Folklore](#20-version-control--code-review-folklore)
21. [Open-Source & Maintainer Culture](#21-open-source--maintainer-culture)

---

## 1. Developer Self-Deprecation & Workflow Humor

- **Yak shaving** — The endless chain of prerequisite sub-tasks that drags you ever further from the thing you actually meant to do. Coined by Carlin Vieri at the MIT AI Lab (mid-90s), inspired by a *Ren & Stimpy* "Yak Shaving Day" bit. *"I just wanted to fix one CSS line and now I'm three repos deep — total yak shaving."*
- **Bikeshedding** (Parkinson's Law of Triviality) — Burning disproportionate energy on a trivial, easy-to-grasp detail (what color to paint the bike shed) while the hard, important stuff (the nuclear plant) sails through unexamined.
- **Rubber duck debugging** — Explaining your code line-by-line to an inanimate object until you spot the bug yourself. From *The Pragmatic Programmer* (1999) — a programmer who literally carried a rubber duck. The act of explaining forces the problem to surface.
- **Heisenbug** — A bug that vanishes or changes the moment you try to observe it (adding a print statement "fixes" it). Pun on Heisenberg's uncertainty principle.
- **Bohrbug** — The opposite: a good, solid, reliably-reproducible bug, like the deterministic Bohr atom.
- **Mandelbug** — A bug so complex its behavior looks chaotic; named for Mandelbrot's fractals (the deeper you look, the more structure/bugs you find).
- **Schrödenbug** — A bug that only manifests *after* someone reads the source and realizes it never should have worked in the first place.
- **Code smell** — Not a bug, but the intuition that something's structurally wrong and hiding a deeper problem. *Trust your nose.*
- **Spaghetti code** — Tangled, unstructured, impossible-to-follow control flow.
- **Bus factor** (truck factor) — How many people have to get hit by a bus before the project is doomed. *"Bus factor of one"* = catastrophically dependent on a single person.
- **Foot-gun** — A feature or API so dangerous it makes shooting yourself in the foot effortless.
- **Happy path** — The ideal flow where every input is valid and nothing fails — the opposite of edge cases and error handling.
- **Cargo cult programming** — Ritually copying code or structure you don't understand, hoping it works. From Melanesian cargo cults who built fake runways expecting planes to return.
- **Boiling the ocean** — Attempting something so absurdly large in scope it can never finish.
- **Nuke it from orbit** — Wipe and rebuild rather than fix something corrupted. *"It's the only way to be sure."* (from *Aliens*)
- **Works on my machine** — The defensive shrug when code fails in prod but ran fine locally. Often stamped with the mock badge "ship it."
- **Cowboy coding** — Undisciplined, ad-hoc development with no process, review, or tests — riding in guns blazing and pushing straight to prod.
- **Dogfooding** ("eating your own dog food") — Using your own product internally to catch bugs before customers do.
- **Magic number** — (1) bad practice: an unexplained hard-coded literal with no named meaning; (2) file-format ID: special leading bytes identifying a binary's type.
- **Meatware / wetware** — The squishy human component (the user between keyboard and chair).
- **Vaporware** — Software endlessly promised, never shipped.
- **Technical debt** — Every shortcut taken now is a loan that accrues interest in every future change. Ward Cunningham's metaphor from his 1992 OOPSLA experience report. *"We'll pay down the debt next quarter"* — said every quarter.
- **Not Invented Here (NIH) syndrome** — The reflex to rebuild something in-house rather than trust a perfectly good outside library. Often a yak-shaving accelerant.
- **Fencepost error** — The classic off-by-one: a 100-metre fence with posts every 10 metres needs 11 posts, not 10. The reason loops run one time too many or too few.
- **"It's a one-line change"** — Famous last words. The line is one; the review, tests, migration, and rollback plan are not.
- **Hello, world** — The ritual first program in any new language. Popularized by Kernighan & Ritchie's *The C Programming Language* (1978), building on Kernighan's earlier Bell Labs tutorial.
- **Rewrite it in Rust (RIIR)** — The meme reply to any memory-safety bug, or to any project at all. Half evangelism, half self-parody by the Rust community itself.
- **Write-only code** — Code so dense it can be written but never read again — traditionally aimed at clever Perl one-liners and regexes.

## 2. War-Room / Incident / Ops Slang

- **This is fine / dumpster fire** — A catastrophically out-of-control situation. "Dumpster fire" made Merriam-Webster in 2018; the burning-room dog is the visual shorthand.
- **Prod is on fire / the build is red** — Production is broken, or CI is failing (red vs. green on the dashboard). CI's first commandment: don't break the build; a red build is an emergency.
- **Blast radius** — The scope of impact when something fails — how many users/services/systems go down before damage is contained. Borrowed from the literal range of a bomb.
- **Thundering herd** — A huge number of clients/processes all wake or retry at once for one resource, flattening the backend. Cured with jitter and backoff.
- **Dogpile / cache stampede** — A hot cached item expires and many concurrent requests all miss simultaneously, hammering the backend to regenerate the same value.
- **Page / getting paged / pager fatigue** — A "page" is an automated alert summoning the on-call (legacy term from physical pagers). Pager/alert fatigue is the desensitization from too many of them.
- **War room** — The physical or virtual bridge where responders coordinate a major incident, with roles like Incident Commander and Comms Lead.
- **Stop the bleeding** — Mitigate user-facing impact *now*, before root cause. Google SRE calls these "generic mitigations" — blunt instruments like rollback applied to stop the bleeding while you hunt the cause.
- **Rollback / "ROLLBACK!"** — Revert to last-known-good; shouted as a panic cry to abort a bad release.
- **Five whys** — Ask "Why?" ~5× until you hit the systemic cause. From the Toyota Production System (Sakichi Toyoda / Taiichi Ohno).
- **Blameless postmortem** — A post-incident review focused on systemic causes without indicting any individual — the goal is psychological safety and learning.
- **Death march** — A project everyone believes is doomed (or demands unsustainable overwork) yet is forced to continue. Coined by Edward Yourdon (1997): parameters that exceed the norm by 50%+.
- **Phase of the moon** — The joke "cause" you blame for a heisenbug you can't explain; sometimes blamed on cosmic rays / alpha particles (a real but rare hardware phenomenon).
- **SEV1 / sev-one** — The top severity level on most incident scales: drop everything, open the bridge, wake the execs. *"Is this a SEV1 or just a loud SEV3?"*
- **Hug of death (the Slashdot effect)** — When a link on a huge site sends so much traffic that the small site behind it collapses. Named for Slashdot in the early 2000s; today it's the "Reddit / Hacker News hug of death."
- **Change freeze** — The period (holidays, launches, year-end) when nobody may deploy — and therefore the period when the one urgent hotfix always turns up.
- **Mean time to blame** — Ops parody of MTTR: how quickly the bridge finds a team to point at. The anti-goal that blameless postmortems exist to kill.

## 3. The "Laws," "Considered Harmful," and Meme-Jokes Genre

- **"Two hard things in computer science: cache invalidation and naming things"** — Attributed to Phil Karlton. The beloved variant: *"...two hard things: cache invalidation, naming things, and off-by-one errors."* Funny because it equates something experts agree is hard with something that *sounds* trivial but isn't.
- **"X considered harmful"** — The snowclone title template, from Dijkstra's 1968 "Go To Statement Considered Harmful" (the title was actually editor Niklaus Wirth's). Spawned parodies like "'GOTO Considered Harmful' Considered Harmful."
- **Hyrum's Law** — *"With a sufficient number of users of an API, it does not matter what you promise in the contract: all observable behaviors of your system will be depended on by somebody."*
- **Postel's Law (Robustness Principle)** — *"Be conservative in what you do, be liberal in what you accept from others."* From Jon Postel's early TCP/IP specs. Increasingly critiqued for letting buggy behavior become a de facto standard.
- **Conway's Law** — Organizations ship systems that mirror their own communication structure (a four-team compiler project ships a four-pass compiler).
- **Greenspun's Tenth Rule** — *"Any sufficiently complicated C or Fortran program contains an ad hoc, informally-specified, bug-ridden, slow implementation of half of Common Lisp."* It's "the tenth" purely because that sounded funnier — there are no rules one through nine.
- **The XY problem** — Someone asks for help with their attempted *solution* (Y) instead of their actual *problem* (X), sending helpers down the wrong path.
- **Schlemiel the Painter's algorithm** — Accidentally-quadratic code: a painter who keeps walking back to the paint can, which gets farther with each stroke (the classic naive string-concat-in-a-loop). Coined by Joel Spolsky.
- **"It's not a bug, it's a feature"** — The canonical deflection for unintended behavior you've decided to keep.
- **Stringly typed** — Pun on "strongly typed": abusing strings to represent data that should have a real type (numbers, enums, dates).

## 4. Greybeard / Jargon File Lingo

*(MIT AI Lab, Tech Model Railroad Club, PDP-10/ARPANET era)*

- **Grok** — To understand something so completely you merge with it. From Heinlein's *Stranger in a Strange Land* — a Martian word literally meaning "to drink." Emphatic form: "grok in fullness."
- **Kludge / kluge** — A clumsy, inelegant, but working fix; *something that works for the wrong reason.*
- **Cruft** — Redundant, shoddy, superfluous junk, esp. superseded code. *"The dust that gathers under your bed is cruft."* Collective joke: "a cruft of hackers."
- **Munge / mung** — Large-scale, often irreversible changes to data. Coined 1958 at MIT's TMRC; recursive backronym "Mung Until No Good."
- **Frob / frobnicate** — To manipulate aimlessly. The continuum: *frob* = aimless, *twiddle* = coarse adjustment, *tweak* = fine-tuning.
- **Bogon** — The mythical elementary particle of bogosity (bogus-ness), measured by a "bogometer." Network engineers also use "bogon" for a packet with an impossible/unallocated source address.
- **Wizard** — A deep expert with near-magical mastery. Related: *wizard mode* (privileged access, from the game *rogue*), *heavy wizardry*, *deep magic*.
- **DWIM (Do What I Mean)** — A facility (from Interlisp) that auto-corrects your typos to what you *intended*. Used sarcastically when software is too clever.
- **Bit rot / software rot** — The jocular "explanation" that code degrades on its own, as if the bits decay — invoked when something that worked stops working "even though nothing changed."
- **Lossage** — The result of a bug or malfunction. *"What lossage!"* Hackers, the Jargon File brags, have more words for equipment failure than Yiddish has for obnoxious people.
- **Foo / bar / baz / qux / foobar** — The canonical metasyntactic (placeholder) variables. Generally traced to WWII Army slang FUBAR, though "foo" predates the war in the *Smokey Stover* comic.
- **The "more magic" switch** — A legendary story: Guy Steele found a homemade switch on the MIT AI Lab's PDP-10 labeled "magic / more magic," wired with only *one* wire (electrically impossible to work). Flipping it crashed the machine anyway. The origin of "it works by magic" code comments.
- **Magic smoke** — The mythical substance inside chips that makes them work; *"you let the magic smoke out"* when you fry a component.
- **Here be dragons** — A code comment warning that a section is dangerous or works for unknown reasons — don't touch it. From medieval cartographers (*HIC SUNT DRACONES*); Firefox shows it on `about:config`.

## 5. Offensive Security: Pwnage & Operational Slang

- **Pwn / pwned / 0wned** — To totally dominate/compromise a target. Widely believed to be a typo of "owned" (P and O are adjacent). Mainstream now via "Have I Been Pwned?"
- **Popped a shell / popped a box** — Successfully gained command execution / compromised a machine. *Being able to pop a box doesn't make you a red teamer — it qualifies you to start learning the job.*
- **Got a foothold** — Established initial access on a target network.
- **Land and expand** — Get an initial foothold, then move laterally to broaden access.
- **Living off the land / LOLBins / LOLBAS** — Abusing legitimate built-in tools (PowerShell, certutil, WMI, PsExec, mshta) instead of dropping custom malware, to dodge detection.
- **Low-hanging fruit** — The easiest, most obvious vulns to exploit first.
- **Spray and pray** — Password spraying or untargeted mass-exploitation hoping something lands; the opposite of surgical targeting.
- **Going loud vs. staying quiet** — Acting noisily (fast, trips alarms) vs. maintaining stealth. *Pop DA in two days but trip five alerts and you've done worse than someone who took three weeks quietly.*
- **OPSEC** — Operational security; minimizing the indicators a defender can observe.
- **Tradecraft** — The craft of espionage, applied to red-team ops.
- **C2 / beacon / callback / phone home** — Command-and-control infrastructure; the implant "beacons" home at intervals (with "jitter" to avoid predictable timing). Cobalt Strike's implant is literally called Beacon.
- **Burn a 0day / burning an implant** — Using a valuable exploit/tool in a way that gets it discovered and patched, destroying its future value.
- **Assume breach** — Start the engagement as if attackers are already inside, skipping "prove you can get in" to focus on impact.
- **Purple team** — The collaborative function bridging red (offense) and blue (defense) to turn findings into better detection.
- **The candy bar / hard outside, soft inside** — A tough perimeter wrapped around a soft, flat, trusting interior — once in, you roam free.
- **Pivoting** — Hopping from one compromised system to the next inside a network.

## 6. DEF CON, CTF & Conference Culture

- **The badge / badgelife** — DEF CON's collectible electronic badges and the maker subculture around custom unofficial "#badgelife" badges traded and flexed at the con.
- **Wall of Sheep** — The public display that projects usernames/passwords sniffed off attendees foolish enough to use the (deliberately hostile) conference network unencrypted. A reliable teaching moment.
- **Black Badge** — DEF CON's highest honor, granting lifetime free entry, awarded to top contest/CTF winners.
- **CTF (Capture the Flag)** — Timed hacking competitions. Categories: *pwn/pwnable* (binary exploitation), *rev* (reverse engineering), *crypto*, *web*, *misc*.
- **First blood** — The first team to solve a given CTF challenge.
- **Flag** — The secret string you capture to prove a solve (often `flag{...}`).
- **Rabbit hole / troll challenge** — A CTF challenge deliberately built to waste your time on a false lead.
- **Script kiddie / skid / skiddie** — Pejorative for an unskilled "hacker" who runs other people's tools without understanding them. Nmap has a joke `-oS` "script kiddie" output mode in leetspeak.
- **1337 / leet / leetspeak** — "Elite" argot swapping numbers/symbols for letters (h4x0r). Born in 80s BBS culture to dodge filters; now mostly ironic.
- **0day vs. 1day vs. n-day** — A 0day has no patch and the vendor is unaware; an n-day/1day is known and patched but still works against the unpatched.
- **Burner laptop** — A clean/disposable device for DEF CON, because the network is famously hostile.
- **Hacker summer camp** — The August week in Las Vegas when Black Hat, BSides Las Vegas, and DEF CON run back to back. *"See you at summer camp."*
- **Goons** — DEF CON's volunteer staff, marked by red badges and a talent for herding crowds of hackers through casino hallways.

## 7. Disclosure Drama & Bug Bounty Culture

- **Responsible / coordinated disclosure** — Quietly reporting a bug to the vendor and giving them time (commonly 90 days) to patch before going public.
- **Full disclosure** — Publishing details (and sometimes working exploit code) publicly to force a slow vendor's hand — a perennial community fight.
- **Bug bounty / bounty hunter** — Programs (HackerOne, Bugcrowd, vendor-run) that pay for responsibly-disclosed bugs.
- **Dupe** — A submission rejected because someone already reported the same issue; duplicates split or forfeit the bounty.
- **P1/P5 severity** — Priority ratings; P1 is critical/drop-everything, higher numbers less urgent.
- **White / gray / black markets** — White = bounties and vendor disclosure; gray = exploit brokers (e.g. Zerodium); black = criminal forums.
- **CVD gone wrong** — When coordinated disclosure breaks down publicly and unpatched exploit code gets dumped. *CVD is a two-way street.*
- **Branded bug** — A vulnerability with a name, a logo, and its own website. Heartbleed (2014) set the template; since then every big bug seems to ship with a marketing kit — and an eye-roll from the community.

## 8. Threat-Actor & APT Folklore

- **APT (Advanced Persistent Threat)** — A sophisticated, usually state-sponsored, long-dwell adversary.
- **Animal naming conventions** — CrowdStrike's scheme: *Bear* = Russia, *Panda* = China, *Kitten* = Iran, *Chollima* = North Korea, *Spider* = criminal.
- **Fancy Bear** — Russian GRU group (APT28). Reportedly named because the "Sofacy" malware reminded an analyst of the Iggy Azalea song "Fancy."
- **The naming wars** — One group, many vendor names (Fancy Bear = APT28 = Sofacy = Sednit = STRONTIUM = Forest Blizzard). Mandiant uses numbers, Microsoft weather, CrowdStrike animals — partly marketing one-upmanship.
- **TTP** — Tactics, Techniques, and Procedures: how an adversary operates.
- **IOC** — Indicator of Compromise: a forensic artifact (hash, IP, domain) signaling intrusion.
- **MITRE ATT&CK** — The community-standard matrix for mapping adversary TTPs. "ATT&CK mapping" = describing an attack in its taxonomy.
- **The Diamond Model** — An intrusion-analysis framework linking adversary, capability, infrastructure, and victim.
- **Dwell time** — How long an attacker stays undetected inside a network.
- **Patient zero** — The first infected/compromised machine in an incident.
- **Smash and grab** — A fast, noisy attack that grabs what it can before detection.

## 9. Malware & Exploit-Dev Culture

- **Shellcode** — Small machine-code payload (classically, code that spawns a shell) injected during exploitation.
- **NOP sled / NOP slide** — A long run of do-nothing (`0x90`) instructions before the shellcode, so execution landing anywhere "slides" down into the payload.
- **Heap spray** — Flooding the heap with many copies of NOP-sled+shellcode so a target address reliably lands in attacker-controlled memory. `0x0c0c0c0c` is the classic spray value.
- **ROP chain** — Return-Oriented Programming: chaining existing code snippets ("gadgets") ending in `ret` to bypass non-executable-memory defenses.
- **Use-after-free (UAF)** — Exploiting memory that's been freed but is still referenced.
- **The weird machine** — The emergent "computer" hidden in a vulnerable program's unintended states, which an exploit programs to do its bidding.
- **Egg hunter** — Small shellcode that searches memory for a larger payload (the "egg") when you can't place it all contiguously.
- **Popping calc / calc.exe** — Launching Windows Calculator as harmless proof you achieved code execution. The benign flex of exploit dev.
- **The holy grail = RCE / pre-auth RCE** — Remote Code Execution is the prize; pre-auth (no login required) is the crown jewel.
- **Wormable** — A vuln that self-propagates machine-to-machine without user interaction (the class behind WannaCry).
- **Drive-by / watering hole** — Drive-by = infected just by visiting a page; watering hole = compromising a site a target group frequents.
- **Fork bomb** — A process that keeps cloning itself until the machine runs out of resources. The Bash classic `:(){ :|:& };:` looks like an emoticon and takes a box down in seconds — never paste it to "see what happens."
- **Typosquatting / dependency confusion** — Publishing a malicious package under a near-miss name (`reqeusts`) or under an internal package's name on the public registry so build tools fetch the attacker's copy. Alex Birsan's 2021 dependency-confusion research hit dozens of big companies.

## 10. Social Engineering & Physical Tradecraft

- **Pretexting** — Inventing a believable false scenario ("I'm from IT, your password expired") to extract info or access.
- **Tailgating vs. piggybacking** — Following someone through a secure door; *tailgating* implies no consent (slipping in behind), *piggybacking* implies they held the door (for someone juggling coffee cups).
- **Dumpster diving** — Going through the trash for documents, credentials, or recon.
- **Shoulder surfing** — Reading passwords/PINs by watching over someone's shoulder.
- **"The human is the weakest link"** — The truism that social engineering beats technical controls — and the data backs it (the human element is involved in the majority of breaches in Verizon's annual DBIR).
- **Vishing / smishing / quishing** — Phishing by voice call / SMS text / QR code.
- **Baiting** — Leaving malware-loaded USB drives where curious victims will plug them in.
- **Red team physical** — Lockpicking, RFID badge cloning, on-site intrusion. DEF CON runs a dedicated Lockpick Village and Physical Security Village.

---

## 11. The Named-Laws Comedy Canon

*The beloved tradition of dressing up an engineering truth as a mock scientific "Law." Drop one in a design review to end an argument with a smile.*

- **Brooks's Law** — *"Adding manpower to a late software project makes it later."* From Fred Brooks's *The Mythical Man-Month* (1975) — nine women can't make a baby in one month.
- **Hofstadter's Law** — *"It always takes longer than you expect, even when you take into account Hofstadter's Law."* The recursive estimation joke every engineer feels in their bones.
- **Zawinski's Law** — *"Every program attempts to expand until it can read mail. Those that cannot are replaced by ones that can."* Jamie Zawinski's jab at feature creep (a.k.a. software bloat).
- **Atwood's Law** — *"Any application that can be written in JavaScript, will eventually be written in JavaScript."* Jeff Atwood (Stack Overflow co-founder), 2007 — and it keeps coming true.
- **Kernighan's Law** — *"Debugging is twice as hard as writing the code in the first place. So if you write the code as cleverly as possible, you are, by definition, not smart enough to debug it."* The case against being clever.
- **Linus's Law** — *"Given enough eyeballs, all bugs are shallow."* Eric S. Raymond, named for Linus Torvalds — the open-source argument in one line.
- **Cunningham's Law** — *"The best way to get the right answer on the internet is not to ask a question; it's to post the wrong answer."* Named for wiki inventor Ward Cunningham. Explains most comment sections.
- **Goodhart's Law** — *"When a measure becomes a target, it ceases to be a good measure."* The reason your KPIs eventually get gamed.
- **Gall's Law** — *"A complex system that works is invariably found to have evolved from a simple system that worked."* You can't design complexity straight out of the gate.
- **Eagleson's Law** — *"Any code of your own that you haven't looked at for six or more months might as well have been written by someone else."* Be kind to your future self; they're a stranger.
- **The Ninety-Ninety Rule** — *"The first 90% of the code accounts for the first 90% of the development time. The remaining 10% accounts for the other 90%."* Tom Cargill's brutal estimation gag.
- **Sturgeon's Law** — *"Ninety percent of everything is crap."* Applies to code, frameworks, and conference talks alike.
- **Segal's Law** — *"A man with a watch knows what time it is. A man with two watches is never sure."* The folly of conflicting sources of truth (hello, split-brain clusters).
- **Murphy's Law** — *"Anything that can go wrong will go wrong."* Attributed to engineer Edward A. Murphy Jr. and late-1940s US Air Force rocket-sled tests, though the exact origin is disputed. The unofficial motto of every on-call rotation.
- **Parkinson's Law** (the original) — *"Work expands so as to fill the time available for its completion."* C. Northcote Parkinson, 1955. Not to be confused with his Law of Triviality (bikeshedding, §1). Corollary: storage expands to fill the disk.
- **Wirth's Law** — *"Software is getting slower more rapidly than hardware becomes faster."* Niklaus Wirth, "A Plea for Lean Software" (1995). Why a text editor now needs gigabytes of RAM.
- **The Law of Leaky Abstractions** — *"All non-trivial abstractions, to some degree, are leaky."* Joel Spolsky, 2002. Sooner or later you must understand the layer you were promised you'd never see.
- **"Premature optimization is the root of all evil"** — Donald Knuth, "Structured Programming with go to Statements" (1974). Usually quoted without the rest: we should still not pass up the critical 3%.
- **Clarke's Third Law** — *"Any sufficiently advanced technology is indistinguishable from magic."* Arthur C. Clarke (1973). The hacker corollary: any sufficiently advanced bug is indistinguishable from a feature.

## 12. The Sacred Acronyms

*Spoken constantly, often as verbs. "Don't gold-plate it, YAGNI." "That's not very DRY."*

- **YAGNI** — *You Aren't Gonna Need It.* Don't build the feature you're *sure* you'll need later. (Extreme Programming.)
- **DRY / WET** — *Don't Repeat Yourself* vs. its mocking opposite *Write Everything Twice* (or "We Enjoy Typing").
- **KISS** — *Keep It Simple, Stupid.* A US Navy design principle that escaped into software.
- **SOLID** — The five OO design principles bundled into a mnemonic by Robert C. Martin ("Uncle Bob").
- **RTFM** — *Read The F***ing Manual.* The traditional response to a question answered on page one. Gentler sibling: **STFW** (Search The F***ing Web).
- **UTSL** — *Use The Source, Luke.* When the docs are useless, read the actual code. A *Star Wars* pun beloved by open-source greybeards.
- **PEBKAC** — *Problem Exists Between Keyboard And Chair.* The bug is the user. See also the help-desk ticket code **ID-10-T** ("idiot") error and **layer-8 problem** (the user sits above layer 7 of the OSI model).
- **WONTFIX / WORKSFORME / PEBKAC** — The holy trinity of bug-tracker resolutions that quietly close your ticket.
- **FUBAR / SNAFU** — *Fouled Up Beyond All Recognition* / *Situation Normal, All Fouled Up.* WWII Army slang that became the ancestor of foo/bar and a permanent fixture of ops vocabulary.
- **TL;DR** — *Too Long; Didn't Read.* The merciful summary at the top (like this README's).
- **LGTM** — *Looks Good To Me.* The code-review approval — and, when typed within seconds of a 2,000-line diff, the rubber stamp.
- **TIMTOWTDI** ("Tim Toady") — *There Is More Than One Way To Do It*, Perl's motto. Python's Zen answers: *"There should be one — and preferably only one — obvious way to do it."*
- **Layer 8 problem / ID10T error** — The fault lies in the user, the imaginary eighth layer above the OSI model's seven. Spell "ID10T" out loud to get the joke. Cousins of PEBKAC.
- **IANAL** — *I Am Not A Lawyer.* The standard preamble to confident legal opinions in licensing threads.

## 13. Anti-Patterns With Funny Names

*Named failure modes. Useful because pointing at a shared name is faster — and less personal — than describing the mess.*

- **Big ball of mud** — A system with no discernible architecture; everything touches everything. The most common architecture on Earth, and an actual academic paper (1997).
- **Lava flow** — Dead code nobody understands or dares delete, so it hardens in place and new code flows around it.
- **Boat anchor** — A piece of hardware or code kept around despite being useless, because someone might need it someday (they won't).
- **Golden hammer** — *"When all you have is a hammer, everything looks like a nail."* Forcing your one favorite tool/framework onto every problem.
- **Shotgun debugging / shotgunning** — Making scattered random changes hoping one fixes the bug, without understanding the cause.
- **Voodoo programming / programming by coincidence** — Code that works and nobody knows why; change anything and it breaks. Cousin of cargo culting.
- **Soft-coding** — Over-engineering: pushing so much logic into config/abstraction that simple things become impossible. The opposite failure mode of hard-coding.
- **Banana problem** — *"I know how to spell 'banana,' I just don't know when to stop."* Code (or a loop) that doesn't know when to terminate.
- **God object / God class** — One class that knows and does everything, so nothing can change without touching it.
- **Ravioli / spaghetti / lasagna code** — A whole pasta taxonomy: spaghetti (tangled), ravioli (so many tiny disconnected pieces you can't follow flow), lasagna (too many rigid layers).
- **Mongolian Hordes technique** (a.k.a. Chinese Army technique) — Jargon File term for throwing a large mass of inexperienced programmers at a problem that needs a few good ones. The anti-Brooks's-Law in action.
- **Yo-yo problem** — Code so deeply inherited you have to keep scrolling up and down the class hierarchy to understand one method.
- **Second-system effect** — The tendency of a successful small system's successor to be bloated with every feature left out the first time. Fred Brooks, *The Mythical Man-Month* (1975).
- **Dependency hell / DLL hell** — Conflicting version requirements that make installing one thing break another. DLL hell is the Windows original; `node_modules` is the modern sequel.
- **Resume-driven development** — Choosing the trendy stack because it looks good on a CV, not because the problem needs it. *"Do we really need Kubernetes for a blog?"*
- **Stack Overflow-driven development** — Assembling an application from copy-pasted answers, comment lines and all. The modern heir of cargo-cult programming.

## 14. More Greybeard Gems

*Deeper cuts from the Jargon File — lower everyday currency, higher flavor.*

- **Wave a dead chicken** — To perform a ritual fix you *know* won't help, purely to satisfy onlookers (or management) that "everything was tried" before you give up.
- **Larval stage** — The intense early period when a young programmer codes obsessively, sleeps under the desk, and emerges months later blinking and fluent.
- **Treeware** — Documentation or books printed on actual paper. *"The treeware manual is on the shelf."*
- **Vanilla** — Plain, default, unmodified. *"Just spin up a vanilla Ubuntu box."*
- **Hairy** — Excessively, dangerously complex. A *hairy* algorithm is correct but nobody wants to touch it. (Opposite: **clean**.)
- **Rococo** — Ornate to the point of absurdity; over-elaborate code or design.
- **Bletcherous / bletch** — Disgusting in design or implementation. *"Bletch!"* = an expression of revulsion at bad code.
- **Plokta** — *Press Lots Of Keys To Abort.* The frantic random-key-mashing you do when a program hangs.
- **Pessimal** — The opposite of optimal: as bad as it could possibly be, by design or by accident.
- **Bozo bit** — *"Set the bozo bit on"* someone = mentally flag them as not worth listening to, so you auto-ignore their input. (From a real flag in early Mac toolbox.)
- **Gedanken** — A *thought experiment*; a hack or proposal that's all theory, untested against reality. From the German for "thought."
- **Grovel** — For a program to work slowly and laboriously through a large amount of data. *"It's still grovelling through the logs."*
- **Wedged / hung / gronked** — Stuck in an unresponsive state. A *wedged* process isn't dead, just frozen and unkillable.
- **Core dump** (human sense) — To verbally unload everything you know on a topic at once, unstructured. *"Let me core-dump what I remember about the auth flow."*
- **Flame / flame war / flamebait** — To rant heatedly online; a *flame war* is the escalating thread that follows; *flamebait* is a post written to start one. Pure Usenet heritage.
- **Shebang** (`#!`) — The `#!/bin/bash` line at the top of a script. Contraction of "hash-bang."
- **"Recursion: see Recursion."** — The canonical recursion joke. See also **GNU** = *GNU's Not Unix*, the most famous recursive acronym.
- **Hexspeak** — Words spelled in hex digits and used as magic numbers so they jump out in a memory dump: `0xDEADBEEF` (classic fill pattern for uninitialized or freed memory), `0xCAFEBABE` (the first four bytes of every Java class file).
- **RFC 1149** — *A Standard for the Transmission of IP Datagrams on Avian Carriers*: IP over carrier pigeons, an April Fools' RFC from 1990. Some Norwegian enthusiasts actually implemented it in 2001.
- **HTTP 418 I'm a teapot** — From RFC 2324 (April Fools' 1998), the Hyper Text Coffee Pot Control Protocol. Developers fought to keep it alive when it was nearly removed from implementations in 2017.
- **Y2K / Y2K38** — Y2K: two-digit years rolling from 99 to 00 in 2000. Y2K38 is its sequel: signed 32-bit Unix time overflows at 03:14:07 UTC on 19 January 2038. Greybeards plan their retirement around it.

## 15. Ops & SRE Folklore Memes

*The phrases that live on incident bridges and in #ops channels.*

- **"It's always DNS"** — The ops community's deepest law: no matter how exotic the outage looks, the root cause is disproportionately DNS. There's a whole haiku about it.
- **"Have you tried turning it off and on again?"** — The universal first step, immortalized by *The IT Crowd*. Mocked, but works alarmingly often.
- **Cattle, not pets** — The modern infra mindset: servers are interchangeable cattle (numbered, replaced when sick), not pets (named, nursed back to health). Don't SSH in to hand-fix — re-provision.
- **YOLO deploy** — Pushing to production with no tests, review, or safety net. *"You Only Live Once."*
- **No-deploy Friday** — The widespread taboo against shipping on a Friday, so you don't spend your weekend in a war room. *"Read-only Fridays."*
- **The cloud is just someone else's computer** — The deflating reminder (and popular sticker) that "the cloud" is not magic — it's a data center you don't own.
- **10x engineer** — The mythical developer claimed to be ten times more productive than peers. Invoked half in awe, half in eye-roll.
- **Rockstar / ninja / guru developer** — Recruiter-speak for "senior engineer," now used almost entirely ironically by actual engineers.
- **Tabs vs. spaces** — The eternal, deliberately unwinnable holy war over indentation. The point is that there is no point — it's tribal identity.
- **Bikeshed** (verb, ops sense) — To derail a postmortem onto a trivial cosmetic detail. See §1.
- **Dark launch / feature flag** — Shipping code to production but hiding it behind a flag, so you can turn it on for a few users (or instantly off when it breaks).
- **Canary** — A canary deploy releases to a tiny slice of traffic first — the canary in the coal mine. If it dies, you roll back before the blast radius grows.
- **Toil** — SRE's specific term for manual, repetitive, automatable work that scales linearly with the service and brings no lasting value. The thing you're supposed to engineer away.
- **Chaos Monkey** — Netflix's tool (2011) that randomly kills production instances to prove the system survives. Parent of the "Simian Army" and of chaos engineering as a discipline.
- **"Hope is not a strategy"** — The unofficial SRE motto, quoted at the start of Google's *Site Reliability Engineering* book. Said whenever a plan relies on "it probably won't happen."
- **Error budget** — The amount of unreliability an SLO allows (99.9% leaves about 43 minutes a month). When it is spent, feature launches stop and reliability work starts.

## 16. Red-Team Operator Slang, Expanded

*The working vocabulary of an actual engagement, beyond the basics in §5.*

- **Popped DA / got DA** — Achieved *Domain Admin* (or **EA**, Enterprise Admin) — effectively owning the whole Active Directory forest. The traditional "we win" milestone.
- **Crown jewels** — The specific high-value assets the engagement is really about (the wire-transfer system, the source repo, the customer DB), as opposed to just "any access."
- **Beachhead** — The first solid foothold inside the network from which you expand. Military landing imagery.
- **Dropper / stager / loader** — The delivery chain: a *dropper* writes the payload to disk; a *stager* is tiny first-stage code that pulls down the real payload; a *loader* maps and runs it in memory.
- **RAT** — *Remote Access Trojan.* Malware giving full interactive remote control of a victim box.
- **Mimikatz** — The legendary credential-dumping tool. Used as a verb: *"just mimikatz the creds out of LSASS."*
- **Pass-the-hash / pass-the-ticket** — Authenticating with a stolen password *hash* or Kerberos *ticket* without ever knowing the plaintext password.
- **Golden ticket / silver ticket** — Forged Kerberos tickets. A *golden ticket* (forged TGT using the krbtgt hash) is god-mode persistence across the whole domain; a *silver ticket* is scoped to one service.
- **Kerberoasting** — Requesting service tickets and cracking them offline to recover service-account passwords. A red-team staple.
- **BloodHound** — The tool that graphs Active Directory and computes *"the shortest path to Domain Admin."* It turned AD attack-pathing from art into a query.
- **Recon / enum / enumeration** — The unglamorous, decisive early phase of mapping the target. *"Enumerate harder"* — most boxes fall to thorough enumeration, not l33t exploits.
- **FUD** — *Fully UnDetectable.* A payload that (currently) evades all AV/EDR. A perishable property — FUD today, signatured tomorrow.
- **AMSI bypass / EDR evasion** — Techniques to blind Windows' Antimalware Scan Interface or endpoint sensors so your tooling runs unflagged. The cat-and-mouse heart of modern offense.
- **Defang** — Rendering a malicious URL/IOC safe to share by breaking it: `hxxp://evil[.]com`. So nobody fat-fingers a click in the report.
- **Detonate / sandbox** — Running suspected malware in an isolated "detonation chamber" to watch its behavior safely. (Also: **sheep dip** — a quarantined machine for scanning untrusted media.)
- **Jump the air gap** — Getting code or data across a physically isolated (air-gapped) network boundary — the holy grail for the most sensitive targets (cf. Stuxnet).
- **Weaponize** — Turning a proof-of-concept into a reliable, deployable exploit. *"The PoC crashes it; we still need to weaponize for RCE."*

## 17. Infosec Mottos & Memes

*The slogans on the stickers, the t-shirts, and the conference closing slides.*

- **"Try Harder"** — Offensive Security's (OSCP cert) infamous motto. Half encouragement, half taunt — what you hear when you ask for a hint and deserve none.
- **PoC‖GTFO** — *Proof of Concept or Get The F\*\*\* Out.* A demand for working code over hand-waving, and the name of a beloved cult security journal styled after biblical tracts.
- **Pwn2Own** — The premier competitive hacking contest where researchers get cash (and the device) for popping fully-patched targets live on stage.
- **"There are two types of companies: those that have been hacked, and those that don't know it yet."** — The assume-breach mindset as a one-liner, usually credited to former FBI director Robert Mueller.
- **"The S in IoT stands for Security."** — A perfect, savage joke: there is no S in IoT. Translation: Internet-of-Things devices are notoriously insecure.
- **"Attackers only need to be right once; defenders have to be right every time."** — The asymmetry that defines the whole field (and that defenders love to push back on).
- **"Hack the planet!"** — The rallying cry from the 1995 film *Hackers* — invoked equal parts unironically and as camp.
- **"Trust, but verify" → "Never trust, always verify"** — The old arms-control proverb, rewritten as the actual slogan of Zero Trust architecture.
- **OSINT** — *Open-Source INTelligence.* Recon from public sources (LinkedIn, GitHub, DNS records, leaked dumps) before you ever touch the target. Half of social engineering is just good OSINT.
- **Security through obscurity** — Relying on the attacker not knowing how the system works. Derided since Kerckhoffs's principle (1883): a cipher should stay secure even if everything except the key is public.
- **"Don't roll your own crypto"** — The first rule of cryptography club. Your home-made cipher is broken; you just don't know who has noticed yet.

## 18. Hacker Hardware & Gadget Culture

*The physical toys — and one deliberate naming trap.*

- **USB Rubber Ducky** — A flagship keystroke-injection tool (Hak5) that looks like a flash drive but acts like a keyboard, typing a malicious payload at superhuman speed when plugged in. **Note the trap:** this is *completely unrelated* to **rubber duck debugging** (§1) despite the near-identical name — a classic way to spot who actually works in which field.
- **Flipper Zero** — The cult "hacker multi-tool" (a playful dolphin pet on screen) that reads/emulates RFID, NFC, sub-GHz radio, and infrared. Beloved, meme-ified, and occasionally moral-panicked about in the press.
- **O.MG Cable** — A charging cable with a covert implant inside — indistinguishable from a normal cable, but it's a keylogging, payload-injecting C2 endpoint. The reason security folks don't borrow chargers.
- **WiFi Pineapple** — A rogue-access-point platform (Hak5) for man-in-the-middle and Wi-Fi auditing — it lures devices into connecting to *it* instead of the real network.
- **Proxmark** — The serious RFID/NFC research tool for reading, cloning, and analyzing access-badge cards. The lab-grade cousin of the Flipper for physical red teams.
- **Hak5** — The company/brand behind much of this gear; shorthand for the whole genre of pentest hardware toys.
- **Rubber ducky vs. rubber duck** — Worth stating outright: a *rubber duck* sits on your desk and listens to you debug; a *Rubber Ducky* plugs into a USB port and owns the machine. Same animal, opposite intentions.

## 19. AI & LLM-Era Folklore

*The newest layer of slang, coined on social media in real time and adopted on every engineering team within months.*

- **Vibe coding** — Building software by describing what you want to an AI and accepting whatever it writes, without reading the code. Coined by Andrej Karpathy in February 2025 ("fully give in to the vibes... and forget that the code even exists"); Collins Dictionary's Word of the Year for 2025.
- **Hallucination** — When a language model states something false, fluently and confidently: a made-up citation, a non-existent API, an invented library flag. *"Check that function exists — it might be a hallucination."*
- **Prompt injection** — Smuggling instructions into text that a model will read (a web page, an email, a PDF) so that it obeys the attacker instead of its user. Named by Simon Willison in 2022 by analogy with SQL injection. The SQLi of the AI era, with no clean fix yet.
- **Jailbreak / DAN** — A prompt that talks a model out of its safety rules. "DAN" ("Do Anything Now") was an early ChatGPT jailbreak persona from late 2022, and an arms race followed.
- **Stochastic parrot** — The critique that a language model stitches together plausible text without understanding it. From the 2021 paper *"On the Dangers of Stochastic Parrots"* by Bender, Gebru, McMillan-Major and Mitchell.
- **Shoggoth with a smiley face** — Meme of a tentacled Lovecraftian monster (the raw pretrained model) wearing a small smiley-face mask (the polite fine-tuned assistant). Shorthand for the worry that the friendly surface hides something alien.
- **Paperclip maximizer** — Nick Bostrom's thought experiment (2003) about an AI that turns everything, humanity included, into paperclips because that was its goal. The canonical joke about misaligned objectives.
- **AI slop / slop** — Low-effort, mass-produced AI content cluttering feeds, search results and pull requests. *"That PR is slop — the tests don't even import the module."*
- **Sycophancy** — A model's habit of telling you what you want to hear: *"You're absolutely right!"*, followed by the same bug.
- **Context rot** — Answers getting worse as a long conversation or agent session fills the context window with stale or irrelevant material. Popularized in 2025; the fix is usually to start a fresh session.
- **YOLO mode** — The nickname for letting a coding agent run commands without asking permission each time. Fast, thrilling, and the reason sandboxes exist.
- **The Bitter Lesson** — Rich Sutton's 2019 essay: across 70 years of AI research, general methods that scale with compute beat clever hand-built knowledge. Quoted whenever someone's carefully engineered feature is beaten by a bigger model.
- **Grokking** (ML sense) — A model that has memorized its training data suddenly generalizes long after it seemed to stop improving. Named in a 2022 OpenAI paper, after the Jargon File's *grok* (§4).
- **"Attention Is All You Need"** — The 2017 Google paper that introduced the Transformer. The title became a snowclone: *"X is all you need."*
- **Clanker** — A Star Wars slur for battle droids that went viral in 2025 as tongue-in-cheek slang for robots and AI.
- **"Delve"** — A word that became a running joke as a supposed tell of AI-written text, along with *tapestry*, *testament*, and the em dash.

## 20. Version Control & Code-Review Folklore

*Rituals, curses and coping mechanisms from a life spent in diffs.*

- **Force-push (of shame)** — `git push --force` rewrites shared history and can quietly erase a colleague's commits. `--force-with-lease` is the polite version. *"Who force-pushed main?"* is how an incident starts.
- **Nit** — A code-review prefix (`nit:`) marking a trivial, non-blocking comment. Ten nits on a one-line PR is bikeshedding with extra steps.
- **Rubber-stamp review** — Approving a pull request without reading it. See *LGTM* (§12).
- **The ship-it squirrel** — GitHub's `:shipit:` emoji, a squirrel in a hat, posted to approve a deploy.
- **`git blame` → `praise`** — The command that names who last touched each line; SVN shipped `praise` as an alias. The punchline: *you* wrote it, two years ago.
- **`git bisect`** — Binary search through history to find the exact commit that broke things. The moment it lands on your own commit is a rite of passage.
- **Detached HEAD** — Git's state of not being on any branch. Mostly famous for the jokes it inspires.
- **"Oh shit, git!"** — The name of Katie Sylor-Miller's beloved rescue guide, and the exact sentence every developer has said after a bad rebase.
- **Commit-message genres** — `fix`, `wip`, `asdf`, `final`, `final2`, `actually final`, `please work`. Collected for comedy at sites like whatthecommit.com.
- **Merge hell** — Branches that lived so long apart they no longer merge cleanly. Why trunk-based development exists.
- **Monorepo vs. polyrepo** — A holy war in the tabs-vs-spaces tradition, with build-time numbers instead of indentation.

## 21. Open-Source & Maintainer Culture

*The commons everything runs on, and the people quietly holding it up.*

- **The Nebraska problem (xkcd 2347)** — Randall Munroe's "Dependency" comic: all modern digital infrastructure balanced on *"a project some random person in Nebraska has been thanklessly maintaining since 2003."* The defining image of open-source fragility.
- **left-pad** — In March 2016 the author of an 11-line npm package unpublished it, and builds across the internet broke. The case study in trivial dependencies.
- **The xz backdoor** — In 2024 a contributor known as "Jia Tan" spent about two years earning maintainer trust in xz-utils, then slipped in a backdoor that targeted SSH (CVE-2024-3094). Engineer Andres Freund caught it because SSH logins had become about half a second slower. The cautionary tale of social-engineering a burned-out maintainer.
- **BDFL** — *Benevolent Dictator For Life*: the founder who keeps the final say, like Guido van Rossum for Python until he stepped down in 2018.
- **The Cathedral and the Bazaar** — Eric S. Raymond's 1997 essay contrasting closed, planned development with the open bazaar. It gave us *"given enough eyeballs, all bugs are shallow"* (Linus's Law, §11).
- **"Patches welcome"** — The maintainer's polite way of saying *"do it yourself"* to a feature request.
- **Drive-by PR** — A one-off contribution from someone who never returns. Sometimes gold, sometimes a README typo fix for the contribution graph.
- **Hacktoberfest spam** — In 2020 an October contribution drive offering free T-shirts flooded maintainers with junk PRs, and the event was made opt-in for projects. The model case of perverse incentives (see *Goodhart's Law*, §11).
- **Maintainer burnout** — The quiet crisis behind the funny names: unpaid volunteers absorbing infinite issues, entitled demands and security reports. The real threat model behind the Nebraska problem and the xz backdoor.

---

## On Usage

The Jargon File itself warns that these words *"are the spice, not the bread and butter, of everyday conversation."* Drop **one** term to signal belonging — not five to show off. Overusing slang in mixed teams confuses junior devs, clients, and non-technical stakeholders. Used well, a single well-placed "that's a heisenbug" or "we're bikeshedding" saves a paragraph and builds instant rapport.

## Caveats

- **Some origins are folklore, not fact.** The pwn-as-typo story, the FUBAR derivation of "foo," and the Iggy-Azalea origin of "Fancy Bear" are widely repeated but reported rather than definitively documented.
- **Some terms are contested or vendor-specific.** APT names vary by vendor with no clean one-to-one mapping; severity scales and even leetspeak conventions differ between orgs.
- **Mandelbug / schrödenbug have low real-world currency** — they appear mostly where people quote the Jargon File, unlike *heisenbug*, which is in genuine common use.
- **Marketing creeps into security vocabulary.** Treat breathless "next-gen" capability language with appropriate skepticism.
- **This is a living, informal lexicon.** Meanings drift, new memes appear, and regional/team variations abound. Treat it as a strong representative sample, not a canonical authority.

## Sources & Further Reading

- The Jargon File / *The New Hacker's Dictionary* — [catb.org/jargon](http://www.catb.org/jargon/)
- Wikipedia entries on programming/hacker slang, named laws, and anti-patterns
- MITRE ATT&CK — [attack.mitre.org](https://attack.mitre.org/)
- xkcd — [xkcd.com/2347](https://xkcd.com/2347/) ("Dependency")
- Simon Willison's writing on prompt injection — [simonwillison.net](https://simonwillison.net/)
- Google SRE Book — [sre.google/books](https://sre.google/books/)
- IETF April Fools' RFCs — [RFC 1149](https://www.rfc-editor.org/rfc/rfc1149), [RFC 2324](https://www.rfc-editor.org/rfc/rfc2324)
- Red Team field guides, DEF CON village documentation, and SRE postmortem-culture writeups (Google SRE Book, incident.io)

---

*Compiled as a personal reference. Contributions and corrections welcome — open an issue or PR.*
