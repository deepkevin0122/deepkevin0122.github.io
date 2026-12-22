export interface ResearchThrust {
  title: string;
  tag: string;
  description: string;
  keywords: string[];
}

export interface Publication {
  title: string;
  authors: string;
  venue: string;
  year: number;
  highlight?: string;
  paperUrl?: string;
  projectUrl?: string;
  codeUrl?: string;
  summary: string;
}

export const SITE = {
  name: 'Xiaorui Zhao',
  chineseName: '赵肖睿',
  handle: 'deepkevin0122',
  alias: 'Deep_Kevin',
  siteUrl: 'https://deepkevin0122.github.io',
  title: 'Xiaorui Zhao (赵肖睿) · Deep_Kevin — Robotics & Embodied AI',
  description:
    'Academic homepage and bilingual technical blog of Xiaorui Zhao (赵肖睿 / Deep_Kevin), Ph.D. researcher in Computer Science & Engineering at The Hong Kong University of Science and Technology (HKUST) advised by Prof. Jiaya Jia, focusing on contact-rich robotic manipulation, interactive reinforcement learning, and Vision-Language-Action models.',
  role: 'Ph.D. Researcher in Computer Science & Engineering',
  advisorName: 'Prof. Jiaya Jia',
  advisorUrl: 'https://jiaya.me/',
  focusLine: 'Robotics · Interactive Real-Robot RL · Contact-Rich Manipulation · VLA Post-Training',
  email: 'deepkevin0122@gmail.com',
  githubUrl: 'https://github.com/deepkevin0122',
  csdnUrl: 'https://blog.csdn.net/deep_kevin',
  // Fill these in anytime to activate buttons automatically:
  affiliation: 'The Hong Kong University of Science and Technology (HKUST)',
  affiliationShort: 'HKUST',
  affiliationUrl: 'https://cse.hkust.edu.hk/',
  scholarUrl: '',
  cvUrl: '',
  bioParagraphs: [
    'Currently, I focus on value calibration for human-in-the-loop reinforcement learning on physical manipulators, contact-rich precision assembly under pose uncertainty, and scalable distributed post-training of Vision-Language-Action (VLA) policies.',
    'Before my graduate research in robotics, I spent years in competitive programming (OI / ICPC) and theoretical algorithms—writing hundreds of technical notes on number theory, combinatorics, graph algorithms, and data structures, now archived alongside my recent robotics and RL reading notes in the blog.',
  ],
};

export const RESEARCH_THRUSTS: ResearchThrust[] = [
  {
    title: 'Trustworthy Value Learning in Interactive Real-Robot RL',
    tag: 'Human-in-the-Loop RL',
    description:
      'Diagnosing and mitigating critic overestimation under sparse completion rewards so physical manipulators learn directly from sparse human corrections with drastically fewer interventions and higher cross-seed reliability.',
    keywords: ['Value Regularization', 'Offline-to-Online RL', 'Sample Efficiency', 'Real-Robot Training'],
  },
  {
    title: 'Contact-Rich Precision Manipulation & Force Control',
    tag: 'Physical Interaction',
    description:
      'Studying tight-tolerance insertion and industrial assembly tasks where visual similarity conceals millimeter-scale contact misalignment, combining geometry-aware representations with compliant impedance control.',
    keywords: ['Precision Insertion', 'Compliance & Impedance', 'Contact Dynamics', 'Franka Research 3'],
  },
  {
    title: 'Distributed Robot Learning & VLA Post-Training',
    tag: 'Systems & Foundation Models',
    description:
      'Building asynchronous multi-GPU actor-learner pipelines for real-world hardware and studying data-centric curation and RL post-training of Vision-Language-Action (VLA) and Diffusion policies.',
    keywords: ['Multi-GPU JAX/PyTorch', 'VLA Post-Training', 'Diffusion Policy', 'Data Valuation'],
  },
];

// Double-blind review notice:
// Uncomment and add entries here once manuscripts are accepted / camera-ready,
// and drop standalone HTML project pages into `public/projects/<slug>/index.html`.
export const PUBLICATIONS: Publication[] = [
  // Example entry when ready to publish:
  // {
  //   title: 'Your Accepted Paper Title',
  //   authors: 'Xiaorui Zhao, ...',
  //   venue: 'RSS / CoRL / ICRA 2027',
  //   year: 2027,
  //   projectUrl: '/projects/paper-slug/',
  //   paperUrl: 'https://arxiv.org/abs/...',
  //   codeUrl: 'https://github.com/deepkevin0122/...',
  //   summary: 'Concise 1-2 sentence takeaway of the paper.',
  // },
];

export const DOUBLE_BLIND_NOTE =
  'Manuscripts on trustworthy value learning for human-in-the-loop real-robot reinforcement learning and contact-rich manipulation are currently under double-blind review at premier robotics venues. Preprints, codebases, and interactive project pages will be linked here upon decision.';
