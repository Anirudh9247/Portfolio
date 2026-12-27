export interface ProjectProcessStep {
  title: string;
  body: string;
  image?: string;
  imageAlt?: string;
  caption?: string;
}

export interface ProjectEntry {
  slug: string;
  issueNumber: string;
  sectionLabel: string;
  title: string;
  subtitle: string;
  isLead: boolean;
  coverImage: string;
  coverAlt: string;
  coverCaption: string;
  isPlaceholderCover: boolean;
  behindTheScenes: string[];
  role: string;
  timeframe: string;
  team: string;
  tools: string[];
  overview: string;
  problem: string;
  constraints: string;
  process: ProjectProcessStep[];
  pullQuote: string;
  result: string;
  whatIdChange: string;
  sources: string[];
  links: {
    live?: string;
    liveNote?: string;
    repo?: string;
  };
}

/**
 * Projects finalized per user direction:
 * 1. QRNG Platform (lead)
 * 2. MentorMesh
 * 3. One-Hello (hackathon game)
 *
 * SentinelMem and Eye-App are intentionally excluded.
 * Only factual details verified from public READMEs/code or user messages are included.
 * Personal role, team size, results, challenges/constraints, and reflections remain [TODO].
 */
export const projects: ProjectEntry[] = [
  {
    slug: 'qrng-platform',
    issueNumber: 'Feature 01',
    sectionLabel: 'Quantum & Data',
    title: 'Quantum Random Number Generator (QRNG) Platform',
    subtitle:
      'A full-stack web application comparing quantum-simulated entropy (Qiskit Aer) against classical pseudo-randomness through statistical tests and interactive charts.',
    isLead: true,
    coverImage: 'qrng-live.png',
    coverAlt:
      'Screenshot of the QRNG Interactive dashboard showing the Bloch Sphere Visualizer, Chi-Square uniformity result, bit frequency distribution chart, and backend-generated plot.',
    coverCaption: 'Live capture from qrng-9kg.pages.dev/dashboard after running a 64-bit Qiskit Aer experiment.',
    isPlaceholderCover: false,
    behindTheScenes: [
      'Uses Qiskit Aer to simulate quantum bit generation (Hadamard gate + measurement) alongside a configurable classical generator.',
      'Runs Shannon Entropy, Chi-Square, and Frequency tests through a FastAPI backend, persisting experiment history in PostgreSQL.',
      '[TODO: add 1–2 personal notes about tradeoffs or surprises]',
    ],
    role: '[TODO: describe your exact role and ownership]',
    timeframe: '[TODO: confirm start and finish dates]',
    team: '[TODO: confirm solo or team size / collaborators]',
    tools: [
      'Next.js 16',
      'React 19',
      'TypeScript',
      'Tailwind CSS v4',
      'Recharts',
      'Three.js / React Three Fiber',
      'Zustand',
      'Python',
      'FastAPI',
      'SQLAlchemy',
      'PostgreSQL',
      'Qiskit & Qiskit-Aer',
      'SciPy / NumPy',
      'Matplotlib',
    ],
    overview:
      'Generates, analyzes, and visualizes random bitstreams from both a Qiskit Aer quantum simulator and a classical pseudo-random generator, with interactive dashboards, comparison views, and PostgreSQL-backed experiment history.',
    problem: '[TODO: describe the problem you set out to solve and any challenges faced]',
    constraints: '[TODO: list technical, hardware, or timeline constraints]',
    process: [
      {
        title: 'Backend Generation & Statistical Testing',
        body: 'FastAPI service (QRNG_PROJECT/backend) exposes endpoints including POST /run-experiment, POST /run-experiment-db, GET /experiments, GET /experiment/{id}, and POST /comparison/compare-rng. Generates quantum bits (Hadamard + measurement via Qiskit Aer) and classical bits, then computes Shannon Entropy, Chi-Square, and Frequency tests with results stored via SQLAlchemy and PostgreSQL.',
        caption: 'Source: QRNG_PROJECT/README.md and backend/requirements.txt.',
      },
      {
        title: 'Interactive Frontend & Visualization',
        body: 'Next.js App Router frontend (QRNG_PROJECT/frontend/src/app) includes dashboard, compare, and history routes. Dependencies include Recharts for charts, Three.js / React Three Fiber / Drei for 3D visuals, Tailwind CSS v4, Axios, Zustand, and Framer Motion.',
        caption: 'Source: QRNG_PROJECT/README.md and frontend/package.json.',
      },
      {
        title: 'Deployment & Packaging',
        body: 'Repository includes render.yaml, docker-compose.yml, cloudbuild.yaml, deploy-cloudrun.sh, and a Vercel deployment configuration. [TODO: add annotated screenshots of dashboard, compare, and history views]',
      },
    ],
    pullQuote: '[TODO: add a real quote or key takeaway from building this platform]',
    result:
      'Co-authored paper "Design and Analysis of a Quantum Random Number Platform" (IJSREM, 2026). [TODO: add any additional verified metrics, findings, or user feedback]',
    whatIdChange: '[TODO: describe what you would change or rebuild differently today]',
    sources: [
      'GitHub repo (qrng_interactive redirects to Quantum_Mini): https://github.com/Anirudh9247/Quantum_Mini',
      'Live app verified: https://qrng-9kg.pages.dev/dashboard (root / rendered blank main; Control Center at /dashboard ran a 64-bit Qiskit Aer experiment successfully after ~30–40s Render backend warm-up)',
      'QRNG_PROJECT/README.md & root README.md',
      'QRNG_PROJECT/frontend/package.json',
      'QRNG_PROJECT/backend/requirements.txt',
      'Uploaded resume PDF (IJSREM 2026 publication reference)',
    ],
    links: {
      live: 'https://qrng-9kg.pages.dev/dashboard',
      liveNote: 'Links directly to /dashboard (the first experiment may take ~30–40s while the Render backend wakes up).',
      repo: 'https://github.com/Anirudh9247/Quantum_Mini',
    },
  },
  {
    slug: 'mentormesh',
    issueNumber: 'Feature 02',
    sectionLabel: 'Product & AI',
    title: 'MentorMesh',
    subtitle:
      'A city-first mentor discovery and matching app supporting Anthropic Claude, OpenAI, and a local Python fallback, plus intent-gated connection requests.',
    isLead: false,
    coverImage: 'mentormesh-live.png',
    coverAlt:
      'Screenshot of the MentorMesh landing page showing the headline "Master the Future. Learn with Experts." and the "Explore Mentors Now" button.',
    coverCaption: 'Live capture from mentor-mesh.vercel.app (captured before the Render map backend responded).',
    isPlaceholderCover: false,
    behindTheScenes: [
      'Code in backend/services/match.py supports both Anthropic Claude (claude-sonnet-4-20250514, default) and OpenAI (configurable, default gpt-4o), falling back to Python city/domain/bio keyword scoring if an LLM call fails.',
      'Chat replies are AI-simulated. They are not messages from real mentors.',
      '[TODO: confirm your personal role, motivation, and hardest challenge]',
    ],
    role: '[TODO: describe your exact role and ownership]',
    timeframe: '[TODO: confirm start and finish dates]',
    team: '[TODO: confirm solo or team size / collaborators]',
    tools: [
      'React 19',
      'Vite',
      'Tailwind CSS v4',
      'React Router v7',
      'Axios',
      'Leaflet / React-Leaflet',
      'FastAPI',
      'SQLAlchemy',
      'SQLite / PostgreSQL',
      'JWT (python-jose & bcrypt)',
      'Anthropic Claude API',
      'OpenAI API',
      'Render & Vercel',
    ],
    overview:
      'Repository implements a city-first mentor directory with role-based JWT authentication, goal-based ranking via Anthropic Claude or OpenAI (with an offline Python keyword fallback), and structured connection requests. Chat replies are AI-simulated. They are not messages from real mentors.',
    problem: '[TODO: confirm the motivation and problem in your own words]',
    constraints: '[TODO: confirm the hardest challenge and constraints you hit]',
    process: [
      {
        title: 'API, Auth & Database Layer',
        body: 'FastAPI backend (backend/routers/auth.py, mentors.py, requests.py) with SQLAlchemy configured for local SQLite or PostgreSQL via DATABASE_URL. Uses bcrypt password hashing and HS256 JWT tokens via python-jose with a 7-day expiry.',
        caption: 'Verified against backend/auth.py, backend/database.py, and backend/routers/*.',
      },
      {
        title: 'Dual-Provider AI Matching & Fallback',
        body: 'In backend/services/match.py, run_ai_match() accepts a provider parameter (defaulting to Anthropic claude-sonnet-4-20250514, also supporting OpenAI gpt-4o via env var). If an API call fails or returns invalid JSON, offline_match_fallback() ranks mentors using Python heuristics (base 30, +40 same city, +15 per domain match, +2 per bio keyword >4 chars, capped at 99).',
        caption: 'Verified against backend/services/match.py.',
      },
      {
        title: 'Frontend App & Future Work',
        body: 'React 19 + Vite frontend styled with Tailwind CSS v4, React Router v7, Axios, and Leaflet / React-Leaflet. Chat replies are AI-simulated. They are not messages from real mentors. Future work listed in the README roadmap includes AI goal refinement, mentor verification badges, personalized discovery feeds, trending mentors, response-time tracking, completion-rate badges, and endorsements.',
        caption: 'Verified against frontend/package.json, backend/services/match.py, and README.md Roadmap.',
      },
    ],
    pullQuote: '[TODO: add a real quote or key takeaway from building MentorMesh]',
    result: '[TODO: add verified outcomes, adoption, feedback, or demo metrics]',
    whatIdChange: '[TODO: describe what you would change or rebuild differently today]',
    sources: [
      'GitHub repo: https://github.com/Anirudh9247/MentorMesh',
      'Code verified: backend/services/match.py, backend/auth.py, backend/database.py, backend/routers/mentors.py, backend/routers/requests.py, backend/schemas.py',
      'Config verified: frontend/package.json, requirements.txt, README.md (Roadmap labeled as future work)',
    ],
    links: {
      live: 'https://mentor-mesh.vercel.app',
      liveNote: 'The mentor map may take about a minute to load on first visit (free-tier server).',
      repo: 'https://github.com/Anirudh9247/MentorMesh',
    },
  },
  {
    slug: 'one-hello',
    issueNumber: 'Feature 03',
    sectionLabel: 'Hackathon Game',
    title: 'One-Hello',
    subtitle:
      'A Godot 4.8 (GDScript) social-connection game developed during a hackathon, centered on building a hostel friendship graph across seven days.',
    isLead: false,
    coverImage: 'project-one-hello.svg',
    coverAlt: 'Temporary placeholder graphic for One-Hello hackathon game [TODO: replace with real screenshot].',
    coverCaption: 'Placeholder cover graphic — replace with a gameplay screenshot.',
    isPlaceholderCover: true,
    behindTheScenes: [
      'Built in Godot 4.8 with GDScript using the GL Compatibility renderer and a 1280×720 canvas layout.',
      'Separates resident data (ResidentData), symmetric friendship graph logic (RelationshipGraph), and turn/phase state (GameManager autoload).',
      '[TODO: add 1–2 personal notes about the hackathon build]',
    ],
    role: '[TODO: describe your exact role and ownership]',
    timeframe: '[TODO: confirm hackathon name and dates]',
    team: '[TODO: confirm solo or team size / collaborators]',
    tools: ['Godot 4.8', 'GDScript', 'GL Compatibility Renderer', 'Jolt Physics (3D configured)', 'Automated Headless Tests'],
    overview:
      'A hostel-set social game structured around a 7-day progression with 3 energy points per day (no carryover). Players use Listen, Help, and Introduce actions to uncover hidden interests, build trust, and grow a connected friendship graph evaluated via BFS connectivity and a nightly snapshot-based triadic-closure ripple pass.',
    problem: '[TODO: describe the hackathon prompt/problem and challenges faced]',
    constraints: '[TODO: hackathon time limit and technical constraints]',
    process: [
      {
        title: 'Gameplay State & Graph Modules',
        body: 'Codebase under scripts/ separates resident_data.gd (six-resident dataset with hidden interests and trust caps), relationship_graph.gd (compatibility/trust gating, symmetric edge creation, BFS connectivity checks, and snapshot-based nightly triadic closure), and game_manager.gd (DAY/NIGHT/FINISHED loop, action validation, signals, and 30s timeout guard for night animations).',
        caption: 'Source: One-Hello PROGRESS.md and scripts/ directory.',
      },
      {
        title: 'Engine Config & Verification',
        body: 'Configured in project.godot (Godot 4.8, GL Compatibility, main scene res://scenes/hostel.tscn, GameManager autoload). Automated headless test script (tests/test_gameplay.gd) covers energy/trust rules, hidden interests, duplicate/invalid introductions, snapshot ripple edge cases, BFS victory, and seventh-night failure.',
        caption: 'Source: One-Hello project.godot and PROGRESS.md.',
      },
    ],
    pullQuote: '[TODO: add a real quote or takeaway from the hackathon]',
    result: '[TODO: add verified hackathon result, demo status, or lessons learned]',
    whatIdChange: '[TODO: describe what you would change with more time]',
    sources: [
      'GitHub repo (now public): https://github.com/Anirudh9247/One-Hello',
      'project.godot, PROGRESS.md, GAME_SPEC.md, and repository file tree (no README.md present)',
    ],
    links: {
      repo: 'https://github.com/Anirudh9247/One-Hello',
    },
  },
];
