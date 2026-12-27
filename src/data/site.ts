export const site = {
  title: 'Alimineti Anirudh — ISSUE 01',
  mastheadName: 'Alimineti Anirudh',
  issueLabel: 'ISSUE 01',
  issueEdition: 'December 2026',
  description:
    'Portfolio of Alimineti Anirudh, a student creative developer in Hyderabad making expressive, usable websites.',
  role: 'Student creative developer',
  location: 'Hyderabad, India',
  availability: {
    sticker: 'Open to work',
    lookingFor: '[TODO: internships / junior roles / freelance]',
    from: '[TODO: start date]',
  },
  contact: {
    email: 'anirudhsriramulu92@gmail.com',
    // [TODO: Confirm whether GitHub/LinkedIn should stay on these URLs or match the resume PDF]
    github: 'https://github.com/Anirudh9247',
    linkedin: 'https://www.linkedin.com/in/anirudh-alimineti-42b4aa292/',
  },
  nav: [
    { label: 'Work', href: '/#work', key: 'work' },
    { label: 'About', href: '/about/', key: 'about' },
    { label: 'Contact', href: '/contact/', key: 'contact' },
  ],
  skillsMasthead: [
    {
      title: 'Backend Architecture',
      plainLabel: 'Python, Java, SQL, FastAPI, Node.js, Express.js, Flask, REST APIs, JWT Authentication',
    },
    {
      title: 'Interface & Web Engineering',
      plainLabel: 'React.js, Next.js, Flutter, JavaScript, Dart, Tailwind CSS, Full-Stack Architecture',
    },
    {
      title: 'AI & Data Systems',
      plainLabel: 'Claude API, Gemini API, RAG Architecture, Prompt Engineering, Scikit-Learn',
    },
    {
      title: 'Database & Storage Desk',
      plainLabel: 'PostgreSQL, SQLAlchemy, Supabase, SQLite, MongoDB, Redis',
    },
    {
      title: 'Release & Quality Engineering',
      plainLabel: 'Git, Docker, Linux, Postman, Vercel, Render, CI/CD, Software Testing',
    },
  ],
  experience: [
    {
      role: 'Full Stack Developer Intern',
      org: 'Specz.co',
      location: 'Hyderabad, India',
      period: '[TODO: confirm exact dates]',
      highlights: [
        '[TODO: confirm 2–3 key responsibilities and only verified metrics you want published]',
      ],
    },
  ],
  education: [
    {
      degree: 'B.Tech in Computer Science Engineering (AI & ML)',
      institution: 'ACE Engineering College, Hyderabad',
      period: '2023 – 2027',
      detail: 'CGPA: 8.78 / 10',
    },
    {
      degree: 'Intermediate (MPC)',
      institution: 'Keshav Smarak Junior College',
      period: '2021 – 2023',
      detail: 'Aggregate score: 93%',
    },
  ],
  publications: [
    {
      title: 'Design and Analysis of a Quantum Random Number Platform',
      venue: 'International Journal of Scientific Research in Engineering and Management (IJSREM), 2026',
      note: 'Co-authored research paper.',
    },
  ],
  certifications: [
    'Google AI-ML Virtual Internship',
    'Cisco Networking Academy Python Essentials',
  ],
  // Omitted per user direction.
  testimonials: [] as Array<{ quote: string; author: string; role: string }>,
} as const;
