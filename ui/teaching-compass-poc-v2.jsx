import { useState, useEffect, useRef } from "react";

/*
  ── Design System Compliance Notes ──
  
  Token System:
  - All colors use --colors-* CSS variables
  - All spacing uses --spacing-* (8pt grid: 4,8,12,16,24,32,40,48,64)
  - All radius uses --radius-* tokens
  - All font sizes use --typography-font-size-*
  - Component tokens for buttons, tables, menu items
  
  Components:
  - Radix UI not available in artifact env → semantic HTML fallback
  - All interactive elements: default/hover/active/focus-visible/disabled states
  - ARIA attributes on all interactive elements
  - Keyboard navigation support
  
  Layout:
  - Admin pattern: header + sidebar + main content
  - Desktop = 2-column structured
  - 8pt spacing system
  
  Rules followed:
  - One primary CTA per screen
  - Muted background for secondary surfaces
  - Skeleton loading (not spinner)
  - Medium weight for emphasis (not color)
  - Body text 14-16px
  - Strict heading hierarchy
  - Subtle hover on table rows
  - Clean information hierarchy
*/

// ─── Mock Data ───────────────────────────────────────────────
const CLASSES = [
  { id: "class_3A", name: "3-A", grade: 3, students: 32 },
  { id: "class_3B", name: "3-B", grade: 3, students: 30 },
  { id: "class_2A", name: "2-A", grade: 2, students: 28 },
];

const STUDENTS = [
  { id: "s01", name: "Yuto Tanaka", classId: "class_3A" },
  { id: "s02", name: "Hana Suzuki", classId: "class_3A" },
  { id: "s03", name: "Ren Watanabe", classId: "class_3A" },
  { id: "s04", name: "Mio Takahashi", classId: "class_3A" },
  { id: "s05", name: "Sora Ito", classId: "class_3A" },
  { id: "s06", name: "Aoi Yamamoto", classId: "class_3A" },
  { id: "s07", name: "Kaito Nakamura", classId: "class_3A" },
  { id: "s08", name: "Mei Kobayashi", classId: "class_3A" },
];

const QUESTIONS = [
  { id: "q1", text: "What did you do last weekend?", topic: "Past tense" },
  { id: "q2", text: "Can you describe your favorite place?", topic: "Descriptive adjectives" },
  { id: "q3", text: "What would you do if you had a million dollars?", topic: "Conditional" },
];

// Answers per AI Agent Question: each question has 3 good examples + 3 needs follow-up (+ rest for "All")
const ANSWERS_BY_QUESTION = {
  q1: [
    { studentId: "s01", name: "Yuto Tanaka", answer: "I went to the park with my friends and we played soccer.", eval: "ok", score: 92 },
    { studentId: "s02", name: "Hana Suzuki", answer: "I go to shopping mall yesterday with my mother.", eval: "needs_followup", score: 45 },
    { studentId: "s03", name: "Ren Watanabe", answer: "Last weekend, I visited my grandmother's house and helped her cook dinner.", eval: "ok", score: 95 },
    { studentId: "s04", name: "Mio Takahashi", answer: "I was reading a book about space. It was very interesting.", eval: "ok", score: 88 },
    { studentId: "s05", name: "Sora Ito", answer: "I played game all day.", eval: "almost", score: 62 },
    { studentId: "s06", name: "Aoi Yamamoto", answer: "I didn't do anything special, but I watched a movie at home.", eval: "ok", score: 85 },
    { studentId: "s07", name: "Kaito Nakamura", answer: "Weekend I go swim.", eval: "needs_followup", score: 30 },
    { studentId: "s08", name: "Mei Kobayashi", answer: "I studied English and practiced piano after lunch.", eval: "ok", score: 90 },
  ],
  q2: [
    { studentId: "s01", name: "Yuto Tanaka", answer: "My favorite place is a quiet café near the river. It has a beautiful view and the coffee is excellent.", eval: "ok", score: 91 },
    { studentId: "s02", name: "Hana Suzuki", answer: "I like park. It is very big and green.", eval: "needs_followup", score: 42 },
    { studentId: "s03", name: "Ren Watanabe", answer: "I would describe my favorite place as a small library with tall bookshelves and soft lighting. It feels very peaceful.", eval: "ok", score: 96 },
    { studentId: "s04", name: "Mio Takahashi", answer: "My favorite place is the beach. The sand is warm, the water is blue, and I love the sound of the waves.", eval: "ok", score: 89 },
    { studentId: "s05", name: "Sora Ito", answer: "The place is nice. I go there sometimes.", eval: "needs_followup", score: 48 },
    { studentId: "s06", name: "Aoi Yamamoto", answer: "It is a mountain with many trees. In autumn the leaves are very beautiful colors.", eval: "ok", score: 86 },
    { studentId: "s07", name: "Kaito Nakamura", answer: "Favorite place is my room. Is small but comfortable.", eval: "needs_followup", score: 35 },
    { studentId: "s08", name: "Mei Kobayashi", answer: "I love the garden behind my house. There are flowers, a small pond, and it's very relaxing.", eval: "ok", score: 88 },
  ],
  q3: [
    { studentId: "s01", name: "Yuto Tanaka", answer: "If I had a million dollars, I would travel around the world and then donate some to charity.", eval: "ok", score: 93 },
    { studentId: "s02", name: "Hana Suzuki", answer: "I will buy a car and a big house if I have money.", eval: "needs_followup", score: 40 },
    { studentId: "s03", name: "Ren Watanabe", answer: "If I had a million dollars, I would start a small school in my hometown and help children learn English.", eval: "ok", score: 95 },
    { studentId: "s04", name: "Mio Takahashi", answer: "I would save half of it and use the rest to study abroad and buy books.", eval: "ok", score: 90 },
    { studentId: "s05", name: "Sora Ito", answer: "If I have million dollars I buy many games.", eval: "needs_followup", score: 44 },
    { studentId: "s06", name: "Aoi Yamamoto", answer: "I would invest some, give some to my family, and keep a little for a nice vacation.", eval: "ok", score: 87 },
    { studentId: "s07", name: "Kaito Nakamura", answer: "I would like to have money. I want buy new phone.", eval: "needs_followup", score: 28 },
    { studentId: "s08", name: "Mei Kobayashi", answer: "If I had that much money, I would learn to fly a plane and open a small restaurant.", eval: "ok", score: 89 },
  ],
};

const ERRORS_UC03 = [
  { type: "tense_error", count: 14, example: "I go to shopping → I went shopping", students: 8 },
  { type: "article_error", count: 11, example: "I played game → I played a game", students: 6 },
  { type: "preposition_error", count: 8, example: "go to shopping → go shopping", students: 5 },
  { type: "subject_verb_agreement", count: 6, example: "we was playing → we were playing", students: 4 },
  { type: "word_order", count: 4, example: "Weekend I go → I went on the weekend", students: 3 },
  { type: "spelling", count: 3, example: "intresting → interesting", students: 3 },
];

// Bad answers + AI teaching suggestion per error type (for Frequent Errors drawer). Each item includes student name for targeting.
const UC03_ERROR_ANSWERS = {
  tense_error: [
    { name: "Hana Suzuki", answer: "I go to shopping mall yesterday with my mother.", suggestion: "Use past tense for a completed time (yesterday). Correct: \"I went to the shopping mall yesterday with my mother.\" Remind students: time words like yesterday/last week → past tense verb." },
    { name: "Kaito Nakamura", answer: "Weekend I go swim.", suggestion: "Fix word order (subject first) and use past tense. Correct: \"I went swimming on the weekend.\" or \"On the weekend I went swimming.\" Teach: Subject + past verb + time phrase." },
    { name: "Sora Ito", answer: "I play game all day on Sunday.", suggestion: "Use past tense and add article. Correct: \"I played a game all day on Sunday.\" Point out: play → played; game needs \"a\" when singular." },
    { name: "Yuto Tanaka", answer: "She go to school every day.", suggestion: "Third person singular needs -s. Correct: \"She goes to school every day.\" Rule: he/she/it + base verb + s/es." },
    { name: "Mei Kobayashi", answer: "We was playing soccer when it started to rain.", suggestion: "Use \"were\" for plural subject. Correct: \"We were playing soccer when it started to rain.\" Remind: I/he/she/it was; you/we/they were." },
    { name: "Aoi Yamamoto", answer: "Last week I go to the park.", suggestion: "Use past tense with time phrase. Correct: \"Last week I went to the park.\" Remind students: last week / yesterday → past tense." },
    { name: "Ren Watanabe", answer: "I go to cinema with my friend last night.", suggestion: "Past time (last night) needs past tense. Correct: \"I went to the cinema with my friend last night.\" Teach: go → went; add article \"the\" before cinema." },
    { name: "Mio Takahashi", answer: "Yesterday she come to my house.", suggestion: "Irregular past: come → came. Correct: \"Yesterday she came to my house.\" Point out: come/came, go/went." },
  ],
  article_error: [
    { name: "Sora Ito", answer: "I played game all day.", suggestion: "Use \"a\" before a singular countable noun. Correct: \"I played a game all day.\" Teach: a/an for one thing (a game, an hour)." },
    { name: "Hana Suzuki", answer: "I have dog and cat at home.", suggestion: "Use articles for countable nouns. Correct: \"I have a dog and a cat at home.\" Or plural: \"I have dogs and cats at home.\"" },
    { name: "Aoi Yamamoto", answer: "We went to park yesterday.", suggestion: "Use \"the\" for a specific place we know. Correct: \"We went to the park yesterday.\" Discuss when to use the vs a." },
    { name: "Kaito Nakamura", answer: "I need to buy new phone.", suggestion: "Use \"a\" before singular countable noun. Correct: \"I need to buy a new phone.\"" },
  ],
  preposition_error: [
    { name: "Hana Suzuki", answer: "I go to shopping every week.", suggestion: "Use \"go shopping\" (no to). Correct: \"I go shopping every week.\" Teach: go + activity (go swimming, go shopping)." },
    { name: "Ren Watanabe", answer: "We discussed about the plan.", suggestion: "Discuss is transitive; no \"about\". Correct: \"We discussed the plan.\" Or: \"We talked about the plan.\"" },
    { name: "Mio Takahashi", answer: "She is good in math.", suggestion: "Use \"at\" for subjects/skills. Correct: \"She is good at math.\" Common: good at, bad at, interested in." },
    { name: "Yuto Tanaka", answer: "We arrived to the station.", suggestion: "Use \"at\" for arrive. Correct: \"We arrived at the station.\" Arrive at (place), arrive in (city/country)." },
  ],
  subject_verb_agreement: [
    { name: "Mei Kobayashi", answer: "We was playing soccer when it started to rain.", suggestion: "Plural subject \"we\" needs \"were\". Correct: \"We were playing soccer when it started to rain.\"" },
    { name: "Hana Suzuki", answer: "She don't like it.", suggestion: "Third person singular: doesn't. Correct: \"She doesn't like it.\" I/you/we/they don't; he/she/it doesn't." },
    { name: "Sora Ito", answer: "They was very happy.", suggestion: "Plural \"they\" needs \"were\". Correct: \"They were very happy.\"" },
  ],
  word_order: [
    { name: "Kaito Nakamura", answer: "Weekend I go swim.", suggestion: "Put subject first. Correct: \"I went swimming on the weekend.\" or \"On the weekend I went swimming.\"" },
    { name: "Aoi Yamamoto", answer: "Yesterday to the park I went.", suggestion: "Normal order: Subject + verb. Correct: \"I went to the park yesterday.\"" },
    { name: "Yuto Tanaka", answer: "Always I eat breakfast at 7.", suggestion: "Adverb after subject or at end. Correct: \"I always eat breakfast at 7.\" or \"I eat breakfast at 7 always.\"" },
  ],
  spelling: [
    { name: "Mio Takahashi", answer: "The movie was very intresting.", suggestion: "Correct spelling: \"interesting\" (e after t). Use a spelling rule or word family: interest → interesting." },
    { name: "Ren Watanabe", answer: "I recieved your message.", suggestion: "Correct: \"received\" (i before e except after c)." },
    { name: "Hana Suzuki", answer: "She is a beatiful person.", suggestion: "Correct: \"beautiful\" (beauty → beautiful)." },
  ],
};

// Teaching advise: top 3 error types with how to teach + examples (for A4 outline / drawer)
const TEACHING_ADVISE_CONTENT = [
  {
    type: "tense_error",
    title: "Tense Error",
    teachHow: "Help students notice time words (yesterday, last week, ago) and choose the correct tense. Teach that these time markers require past tense. Practice with a timeline: 'now' = present, 'before now' = past. Drill regular -ed and high-frequency irregulars (go→went, have→had, do→did).",
    examples: [
      "I went to the park yesterday. (not I go)",
      "She had breakfast at 7. (not She has)",
      "We did our homework last night. (not We do)",
    ],
  },
  {
    type: "article_error",
    title: "Article (a/an/the) Error",
    teachHow: "Teach that singular countable nouns usually need a, an, or the. Use 'a/an' for one of many (first mention); 'the' for something specific or already mentioned. Practice with flashcards: picture of one thing = 'a book', same book again = 'the book'. Contrast with uncountables (water, rice) which don't need a/an.",
    examples: [
      "I played a game. (countable, one of many)",
      "The park was crowded. (specific place)",
      "She is a teacher. (job with a/an)",
    ],
  },
  {
    type: "preposition_error",
    title: "Preposition Error",
    teachHow: "Prepositions are often fixed phrases (good at, interested in, depend on). Teach chunks rather than single words. Use a simple rule where possible: 'arrive at' a building, 'arrive in' a city/country; 'go shopping' (no preposition). Provide substitution tables and gap-fill with common collocations.",
    examples: [
      "I go shopping every week. (not go to shopping)",
      "She is good at math. (not good in)",
      "We arrived at the station. (not arrived to)",
    ],
  },
];

// Teaching content keyed by Repeated Error type label (for Individual Student Teaching advise drawer)
const TEACHING_ADVISE_BY_ERROR_TYPE = {
  "Tense errors": {
    teachHow: "Help students notice time words (yesterday, last week, ago) and choose the correct tense. Teach that these time markers require past tense. Practice with a timeline: 'now' = present, 'before now' = past. Drill regular -ed and high-frequency irregulars (go→went, have→had, do→did).",
    examples: ["I went to the park yesterday. (not I go)", "She had breakfast at 7. (not She has)", "We did our homework last night. (not We do)"],
  },
  "Article omission": {
    teachHow: "Teach that singular countable nouns usually need a, an, or the. Use 'a/an' for one of many (first mention); 'the' for something specific or already mentioned. Practice with flashcards: picture of one thing = 'a book', same book again = 'the book'. Contrast with uncountables (water, rice) which don't need a/an.",
    examples: ["I played a game. (countable, one of many)", "The park was crowded. (specific place)", "She is a teacher. (job with a/an)"],
  },
  "Preposition misuse": {
    teachHow: "Prepositions are often fixed phrases (good at, interested in, depend on). Teach chunks rather than single words. Use a simple rule where possible: 'arrive at' a building, 'arrive in' a city/country; 'go shopping' (no preposition). Provide substitution tables and gap-fill with common collocations.",
    examples: ["I go shopping every week. (not go to shopping)", "She is good at math. (not good in)", "We arrived at the station. (not arrived to)"],
  },
  "Word choice": {
    teachHow: "Teach common confusions: say vs tell (say something; tell someone something), interesting vs interested (thing is interesting; person is interested in), make vs do (make a mistake; do homework). Use substitution tables and correct/incorrect pairs.",
    examples: ["I did a big mistake. → I made a big mistake.", "She said me to come. → She told me to come.", "I am boring. → I am bored."],
  },
  "Word order": {
    teachHow: "Emphasize subject–verb order in English. Use time expressions at the start or end of the sentence (Yesterday I went / I went yesterday). Teach adverb position: often after the subject (I always eat) or at the end.",
    examples: ["I went to the park yesterday. (not Yesterday to the park I went)", "I always eat breakfast at 7. (not Always I eat)", "On the weekend I went swimming. (not Weekend I go swim)"],
  },
};

const RETENTION_UC04 = [
  { item: "Past tense (regular)", used: 24, accurate: 20, rate: 83 },
  { item: "Past tense (irregular)", used: 18, accurate: 12, rate: 67 },
  { item: "Past continuous", used: 8, accurate: 6, rate: 75 },
  { item: "Time expressions", used: 22, accurate: 19, rate: 86 },
  { item: "Conjunction (and/but)", used: 15, accurate: 14, rate: 93 },
];

// Optional: multiple practice attempts per unit for before/after comparison (same item order in each retention)
const UNITS_UC04 = [
  {
    id: "past_tense",
    name: "Past Tense",
    lessonDate: "Feb 5, 2026",
    retention: RETENTION_UC04,
    insight: "Conjunctions show the highest retention (93%). Irregular past tense verbs need reinforcement (67% accuracy). Consider drills focusing on went/saw/made/had.",
    attempts: [
      { date: "Jan 22", retention: [
        { item: "Past tense (regular)", used: 22, accurate: 15, rate: 68 },
        { item: "Past tense (irregular)", used: 16, accurate: 8, rate: 50 },
        { item: "Past continuous", used: 6, accurate: 4, rate: 67 },
        { item: "Time expressions", used: 20, accurate: 16, rate: 80 },
        { item: "Conjunction (and/but)", used: 14, accurate: 11, rate: 79 },
      ]},
      { date: "Feb 5", retention: RETENTION_UC04 },
    ],
  },
  {
    id: "descriptive_adj",
    name: "Descriptive adjectives",
    lessonDate: "Feb 12, 2026",
    retention: [
      { item: "Adjective order", used: 20, accurate: 16, rate: 80 },
      { item: "Comparative (-er/more)", used: 18, accurate: 14, rate: 78 },
      { item: "Superlative", used: 15, accurate: 11, rate: 73 },
      { item: "Very/really + adj", used: 22, accurate: 20, rate: 91 },
    ],
    insight: "Superlative forms need more practice. Adjective order is solid; consider extension with longer noun phrases.",
    attempts: [
      { date: "Feb 5", retention: [
        { item: "Adjective order", used: 18, accurate: 12, rate: 67 },
        { item: "Comparative (-er/more)", used: 16, accurate: 10, rate: 63 },
        { item: "Superlative", used: 12, accurate: 6, rate: 50 },
        { item: "Very/really + adj", used: 20, accurate: 17, rate: 85 },
      ]},
      { date: "Feb 12", retention: [
        { item: "Adjective order", used: 20, accurate: 16, rate: 80 },
        { item: "Comparative (-er/more)", used: 18, accurate: 14, rate: 78 },
        { item: "Superlative", used: 15, accurate: 11, rate: 73 },
        { item: "Very/really + adj", used: 22, accurate: 20, rate: 91 },
      ]},
    ],
  },
  {
    id: "conditional",
    name: "Conditional",
    lessonDate: "Feb 19, 2026",
    retention: [
      { item: "If + present, will", used: 16, accurate: 12, rate: 75 },
      { item: "If + past, would", used: 12, accurate: 8, rate: 67 },
      { item: "Would like / want to", used: 20, accurate: 18, rate: 90 },
    ],
    insight: "Second conditional (if + past, would) is the weakest. More controlled practice with unreal situations recommended.",
    attempts: [
      { date: "Feb 12", retention: [
        { item: "If + present, will", used: 14, accurate: 9, rate: 64 },
        { item: "If + past, would", used: 10, accurate: 5, rate: 50 },
        { item: "Would like / want to", used: 18, accurate: 15, rate: 83 },
      ]},
      { date: "Feb 19", retention: [
        { item: "If + present, will", used: 16, accurate: 12, rate: 75 },
        { item: "If + past, would", used: 12, accurate: 8, rate: 67 },
        { item: "Would like / want to", used: 20, accurate: 18, rate: 90 },
      ]},
    ],
  },
];

// Per-student profile data for UC-05 (Individual Student) + UC-06 (Overview)
const STUDENT_PROFILES = {
  s01: {
    name: "Yuto Tanaka",
    sessions: 14,
    vocab: 340,
    grammarStability: 78,
    avgTurns: 9.2,
    participation: 96,
    frequentExpressions: ["I went to...", "We played...", "It was fun"],
    repeatedErrors: [
      { type: "Tense errors", count: 6, trend: "decreasing" },
      { type: "Article omission", count: 4, trend: "stable" },
    ],
    improvements: [
      { month: "Apr", score: 78 },
      { month: "May", score: 82 },
      { month: "Jun", score: 88 },
      { month: "Jul", score: 85 },
      { month: "Sep", score: 90 },
      { month: "Oct", score: 92 },
    ],
    summary: "Yuto shows strong progress with consistent use of past tense. Minor article errors remain; consider quick drills on a/an/the.",
  },
  s02: {
    name: "Hana Suzuki",
    sessions: 12,
    vocab: 245,
    grammarStability: 58,
    avgTurns: 6.8,
    participation: 88,
    frequentExpressions: ["I go to...", "It was fun", "I like..."],
    repeatedErrors: [
      { type: "Tense errors", count: 18, trend: "decreasing" },
      { type: "Article omission", count: 12, trend: "stable" },
      { type: "Preposition misuse", count: 8, trend: "increasing" },
    ],
    improvements: [
      { month: "Apr", score: 42 },
      { month: "May", score: 48 },
      { month: "Jun", score: 55 },
      { month: "Jul", score: 51 },
      { month: "Sep", score: 62 },
      { month: "Oct", score: 68 },
    ],
    summary: "Hana shows steady improvement in tense accuracy but needs focused attention on articles and prepositions. Encourage more varied sentence structures beyond 'I + verb' patterns.",
  },
  s03: {
    name: "Ren Watanabe",
    sessions: 16,
    vocab: 365,
    grammarStability: 88,
    avgTurns: 10.1,
    participation: 98,
    frequentExpressions: ["I visited...", "I helped...", "We had..."],
    repeatedErrors: [
      { type: "Article omission", count: 3, trend: "decreasing" },
    ],
    improvements: [
      { month: "Apr", score: 88 },
      { month: "May", score: 91 },
      { month: "Jun", score: 93 },
      { month: "Jul", score: 92 },
      { month: "Sep", score: 95 },
      { month: "Oct", score: 95 },
    ],
    summary: "Ren demonstrates strong grammar and varied structures. Suitable for extension tasks or peer modeling.",
  },
  s04: {
    name: "Mio Takahashi",
    sessions: 13,
    vocab: 310,
    grammarStability: 82,
    avgTurns: 8.5,
    participation: 92,
    frequentExpressions: ["I was reading...", "It was...", "I like..."],
    repeatedErrors: [
      { type: "Tense errors", count: 5, trend: "decreasing" },
      { type: "Word choice", count: 7, trend: "stable" },
    ],
    improvements: [
      { month: "Apr", score: 80 },
      { month: "May", score: 84 },
      { month: "Jun", score: 86 },
      { month: "Jul", score: 85 },
      { month: "Sep", score: 88 },
      { month: "Oct", score: 90 },
    ],
    summary: "Mio uses past continuous accurately. Focus on expanding vocabulary for descriptions.",
  },
  s05: {
    name: "Sora Ito",
    sessions: 11,
    vocab: 220,
    grammarStability: 62,
    avgTurns: 7.2,
    participation: 85,
    frequentExpressions: ["I played...", "I like...", "It was..."],
    repeatedErrors: [
      { type: "Tense errors", count: 12, trend: "stable" },
      { type: "Article omission", count: 9, trend: "decreasing" },
    ],
    improvements: [
      { month: "Apr", score: 55 },
      { month: "May", score: 58 },
      { month: "Jun", score: 60 },
      { month: "Jul", score: 59 },
      { month: "Sep", score: 62 },
      { month: "Oct", score: 65 },
    ],
    summary: "Sora is making progress; tense and article accuracy are improving. More speaking practice recommended.",
  },
  s06: {
    name: "Aoi Yamamoto",
    sessions: 15,
    vocab: 295,
    grammarStability: 80,
    avgTurns: 8.8,
    participation: 95,
    frequentExpressions: ["I didn't...", "but I...", "I watched..."],
    repeatedErrors: [
      { type: "Article omission", count: 4, trend: "decreasing" },
    ],
    improvements: [
      { month: "Apr", score: 82 },
      { month: "May", score: 84 },
      { month: "Jun", score: 86 },
      { month: "Jul", score: 85 },
      { month: "Sep", score: 87 },
      { month: "Oct", score: 88 },
    ],
    summary: "Aoi uses negative and contrast structures well. Minor article errors; keep reinforcing.",
  },
  s07: {
    name: "Kaito Nakamura",
    sessions: 10,
    vocab: 180,
    grammarStability: 45,
    avgTurns: 5.5,
    participation: 72,
    frequentExpressions: ["I go...", "I...", "Weekend..."],
    repeatedErrors: [
      { type: "Tense errors", count: 22, trend: "increasing" },
      { type: "Word order", count: 10, trend: "stable" },
    ],
    improvements: [
      { month: "Apr", score: 28 },
      { month: "May", score: 30 },
      { month: "Jun", score: 32 },
      { month: "Jul", score: 29 },
      { month: "Sep", score: 35 },
      { month: "Oct", score: 38 },
    ],
    summary: "Kaito needs targeted support on past tense and sentence order. Consider one-on-one or small group review.",
  },
  s08: {
    name: "Mei Kobayashi",
    sessions: 14,
    vocab: 330,
    grammarStability: 85,
    avgTurns: 9.5,
    participation: 97,
    frequentExpressions: ["I studied...", "I practiced...", "After..."],
    repeatedErrors: [
      { type: "Preposition misuse", count: 3, trend: "decreasing" },
    ],
    improvements: [
      { month: "Apr", score: 85 },
      { month: "May", score: 87 },
      { month: "Jun", score: 89 },
      { month: "Jul", score: 88 },
      { month: "Sep", score: 90 },
      { month: "Oct", score: 92 },
    ],
    summary: "Mei shows strong accuracy and good use of time expressions. Minor preposition practice would help.",
  },
};

function getInitials(name) {
  return name.split(/\s+/).map((s) => s[0]).join("").slice(0, 2).toUpperCase();
}

// Occurrences (transcript sentences) per error type for the drawer
const ERROR_OCCURRENCES = {
  "Tense errors": [
    "I go to shopping mall yesterday with my mother.",
    "Weekend I go swim.",
    "Last week I go to the park.",
    "I play game all day on Sunday.",
    "She go to school every day.",
    "We was playing soccer when it started to rain.",
    "He don't went to the party.",
    "I go to cinema with my friend last night.",
    "Yesterday she come to my house.",
    "They was very happy.",
  ],
  "Article omission": [
    "I played game all day.",
    "I have dog and cat at home.",
    "She is teacher at school.",
    "We went to park yesterday.",
    "He gave me book for my birthday.",
    "I need to buy new phone.",
    "She has idea for the project.",
    "It was best day of my life.",
    "I saw movie last weekend.",
    "He is engineer at big company.",
  ],
  "Preposition misuse": [
    "I go to shopping every week.",
    "We discussed about the plan.",
    "She is good in math.",
    "I am interested on science.",
    "We arrived to the station.",
    "It depends of the situation.",
    "I am looking forward for the holiday.",
    "She is different than her sister.",
  ],
  "Word choice": [
    "The movie was very interesting and fun.",
    "I did a big mistake.",
    "She said me to come early.",
    "I have been there since three years.",
    "He explained me the problem.",
    "I am boring when I have no homework.",
    "She is very sensible person.",
  ],
  "Word order": [
    "Weekend I go swim.",
    "Yesterday to the park I went.",
    "Always I eat breakfast at 7.",
    "Never I have been to Tokyo.",
    "The book which I read it yesterday was good.",
  ],
};

const OVERVIEW_UC06 = {
  classes: [
    {
      name: "3-A",
      vocab: 320,
      grammarStability: 72,
      avgTurns: 8.4,
      participation: 94,
      history: [
        { month: "Apr", vocab: 280, grammarStability: 65, avgTurns: 7.2, participation: 88 },
        { month: "May", vocab: 295, grammarStability: 68, avgTurns: 7.6, participation: 90 },
        { month: "Jun", vocab: 305, grammarStability: 70, avgTurns: 8.0, participation: 92 },
        { month: "Jul", vocab: 310, grammarStability: 71, avgTurns: 8.1, participation: 93 },
        { month: "Sep", vocab: 315, grammarStability: 71, avgTurns: 8.3, participation: 94 },
        { month: "Oct", vocab: 320, grammarStability: 72, avgTurns: 8.4, participation: 94 },
      ],
    },
    {
      name: "3-B",
      vocab: 285,
      grammarStability: 68,
      avgTurns: 7.1,
      participation: 88,
      history: [
        { month: "Apr", vocab: 250, grammarStability: 60, avgTurns: 6.0, participation: 82 },
        { month: "May", vocab: 260, grammarStability: 62, avgTurns: 6.3, participation: 84 },
        { month: "Jun", vocab: 270, grammarStability: 64, avgTurns: 6.6, participation: 85 },
        { month: "Jul", vocab: 275, grammarStability: 66, avgTurns: 6.8, participation: 86 },
        { month: "Sep", vocab: 280, grammarStability: 67, avgTurns: 7.0, participation: 87 },
        { month: "Oct", vocab: 285, grammarStability: 68, avgTurns: 7.1, participation: 88 },
      ],
    },
    {
      name: "2-A",
      vocab: 210,
      grammarStability: 75,
      avgTurns: 6.2,
      participation: 91,
      history: [
        { month: "Apr", vocab: 180, grammarStability: 70, avgTurns: 5.5, participation: 85 },
        { month: "May", vocab: 190, grammarStability: 72, avgTurns: 5.7, participation: 87 },
        { month: "Jun", vocab: 195, grammarStability: 73, avgTurns: 5.9, participation: 88 },
        { month: "Jul", vocab: 200, grammarStability: 74, avgTurns: 6.0, participation: 89 },
        { month: "Sep", vocab: 205, grammarStability: 74, avgTurns: 6.1, participation: 90 },
        { month: "Oct", vocab: 210, grammarStability: 75, avgTurns: 6.2, participation: 91 },
      ],
    },
  ],
};

const CHAT_SUGGESTIONS = [
  "Show all answers to 'What did you do last weekend?'",
  "Which grammar errors appear most frequently?",
  "Show me Hana Suzuki's learning profile",
];

// ─── Shared Components ───────────────────────────────────────

function EvalBadge({ value }) {
  const map = {
    ok: { label: "OK", className: "badge-success" },
    almost: { label: "Almost", className: "badge-warning" },
    needs_followup: { label: "Needs follow-up", className: "badge-danger" },
  };
  const s = map[value];
  return <span className={`badge ${s.className}`} role="status">{s.label}</span>;
}

function TrendIndicator({ trend }) {
  const map = {
    decreasing: { symbol: "↑", className: "trend-positive", label: "Improving" },
    stable: { symbol: "→", className: "trend-neutral", label: "Stable" },
    increasing: { symbol: "↓", className: "trend-negative", label: "Worsening" },
  };
  const s = map[trend];
  return (
    <span className={`trend ${s.className}`} aria-label={`Trend: ${s.label}`}>
      {s.symbol} {s.label}
    </span>
  );
}

function ProgressBar({ value, max = 100, variant = "primary" }) {
  const pct = Math.round((value / max) * 100);
  return (
    <div className="progress-container" role="progressbar" aria-valuenow={value} aria-valuemin={0} aria-valuemax={max}>
      <div className="progress-track">
        <div className={`progress-fill progress-${variant}`} style={{ width: `${pct}%` }} />
      </div>
      <span className="progress-label">{max === 100 ? `${value}%` : value}</span>
    </div>
  );
}

function SparkLine({ data, width = 200, height = 48 }) {
  if (!data || data.length < 2) return null;
  const max = Math.max(...data.map(d => d.score));
  const min = Math.min(...data.map(d => d.score));
  const range = max - min || 1;
  const pad = 6;
  const points = data.map((d, i) => {
    const x = pad + (i / (data.length - 1)) * (width - pad * 2);
    const y = height - pad - ((d.score - min) / range) * (height - pad * 2);
    return `${x},${y}`;
  }).join(" ");
  return (
    <svg width={width} height={height} className="sparkline" aria-label="Improvement trend chart" role="img">
      <polyline fill="none" stroke="var(--colors-blue-9)" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" points={points} />
      {data.map((d, i) => {
        const x = pad + (i / (data.length - 1)) * (width - pad * 2);
        const y = height - pad - ((d.score - min) / range) * (height - pad * 2);
        return <circle key={i} cx={x} cy={y} r="3" fill="var(--colors-neutral-1)" stroke="var(--colors-blue-9)" strokeWidth="2" />;
      })}
    </svg>
  );
}

function ClassGrowthChart({ classes, metric = "vocab", width = 600, height = 300 }) {
  if (!classes || classes.length === 0) return null;
  const colors = ["var(--colors-equ-blue-9)", "var(--colors-green-9)", "var(--colors-amber-9)"];
  const metricLabels = {
    vocab: "Vocabulary",
    grammarStability: "Grammar Stability (%)",
    avgTurns: "Avg Turns",
    participation: "Participation (%)",
  };
  const allValues = classes.flatMap(c => (c.history || []).map(h => h[metric] || 0));
  const max = Math.max(...allValues, 1);
  const min = Math.min(...allValues, 0);
  const range = max - min || 1;
  const padX = 60;
  const padY = 40;
  const chartWidth = width - padX * 2;
  const chartHeight = height - padY * 2;
  const months = classes[0]?.history?.map(h => h.month) || [];
  const gridLines = 5;

  return (
    <div className="class-growth-chart" role="figure" aria-label={`Class growth comparison: ${metricLabels[metric]}`}>
      <svg width={width} height={height} className="class-growth-chart-svg">
        {/* Grid lines */}
        {Array.from({ length: gridLines + 1 }).map((_, i) => {
          const y = padY + (i / gridLines) * chartHeight;
          const value = max - (i / gridLines) * range;
          return (
            <g key={`grid-${i}`}>
              <line
                x1={padX}
                y1={y}
                x2={width - padX}
                y2={y}
                stroke="var(--colors-slate-3)"
                strokeWidth="1"
                strokeDasharray="2,2"
              />
              <text
                x={padX - 8}
                y={y + 4}
                textAnchor="end"
                fontSize="11"
                fill="var(--colors-slate-9)"
              >
                {Math.round(value)}
              </text>
            </g>
          );
        })}
        {/* X-axis labels */}
        {months.map((month, i) => {
          const x = padX + (i / (months.length - 1)) * chartWidth;
          return (
            <text
              key={month}
              x={x}
              y={height - padY + 20}
              textAnchor="middle"
              fontSize="11"
              fill="var(--colors-slate-9)"
            >
              {month}
            </text>
          );
        })}
        {/* Class lines */}
        {classes.map((c, classIdx) => {
          if (!c.history || c.history.length === 0) return null;
          const points = c.history.map((h, i) => {
            const x = padX + (i / (c.history.length - 1)) * chartWidth;
            const y = padY + chartHeight - ((h[metric] - min) / range) * chartHeight;
            return `${x},${y}`;
          }).join(" ");
          return (
            <g key={c.name}>
              <polyline
                fill="none"
                stroke={colors[classIdx % colors.length]}
                strokeWidth="3"
                strokeLinecap="round"
                strokeLinejoin="round"
                points={points}
              />
              {c.history.map((h, i) => {
                const x = padX + (i / (c.history.length - 1)) * chartWidth;
                const y = padY + chartHeight - ((h[metric] - min) / range) * chartHeight;
                return (
                  <circle
                    key={i}
                    cx={x}
                    cy={y}
                    r="4"
                    fill={colors[classIdx % colors.length]}
                    stroke="var(--colors-slate-1)"
                    strokeWidth="2"
                  />
                );
              })}
            </g>
          );
        })}
      </svg>
      {/* Legend */}
      <div className="class-growth-chart-legend">
        {classes.map((c, i) => (
          <div key={c.name} className="class-growth-chart-legend-item">
            <span
              className="class-growth-chart-legend-color"
              style={{ backgroundColor: colors[i % colors.length] }}
            />
            <span className="class-growth-chart-legend-label">{c.name}</span>
          </div>
        ))}
      </div>
    </div>
  );
}

function Skeleton({ width = "100%", height = 16 }) {
  return <div className="skeleton" style={{ width, height }} aria-hidden="true" />;
}

function EmptyState({ title, description, actionLabel, onAction }) {
  return (
    <div className="empty-state" role="status">
      <h3 className="empty-title">{title}</h3>
      <p className="empty-description">{description}</p>
      {actionLabel && (
        <button className="btn btn-primary" onClick={onAction}>{actionLabel}</button>
      )}
    </div>
  );
}

function SectionCard({ title, subtitle, children, variant }) {
  return (
    <div className={`section-card ${variant ? `section-card-${variant}` : ""}`}>
      {(title || subtitle) && (
        <div className="section-card-header">
          {subtitle && <span className="section-card-subtitle">{subtitle}</span>}
          {title && <h3 className="section-card-title">{title}</h3>}
        </div>
      )}
      <div className="section-card-body">{children}</div>
    </div>
  );
}

// ─── UC Panels ───────────────────────────────────────────────

const EVAL_FILTER_OPTIONS = [
  { value: "all", label: "All" },
  { value: "ok", label: "OK" },
  { value: "almost", label: "Almost" },
  { value: "needs_followup", label: "Needs follow-up" },
];

const ANSWER_LIST_TABS = [
  { value: "all", label: "All" },
  { value: "good", label: "Good Example" },
  { value: "needs_followup", label: "Needs follow-up" },
];

// AI Summary content: why scores are higher (Good Example) or lower (Needs follow-up) per question
const AI_SUMMARY_GOOD = {
  q1: "These answers scored higher because they use correct past tense consistently (e.g. went, visited, was reading), clear time expressions (last weekend, after lunch), and varied sentence structure with conjunctions. Strong use of past continuous and irregular past forms (helped, studied) also contributed to the score.",
  q2: "Higher scores here come from rich descriptive language: adjective placement (quiet café, beautiful view), sensory detail (warm sand, blue water, sound of the waves), and full sentences with subordination. Students also used topic-specific vocabulary (peaceful, relaxing) and avoided article errors.",
  q3: "These responses scored well due to correct second conditional form (If I had … I would …), varied and realistic ideas, and coherent multi-clause sentences. Use of 'would' for hypotheticals and consistent past-tense in the if-clause were key scoring factors.",
};
const AI_SUMMARY_NEEDS_FOLLOWUP = {
  q1: "Scores are lower mainly due to tense errors (e.g. present 'go' instead of past 'went', 'I play' instead of 'I played'), missing articles ('I played game' → 'a game'), and word-order issues ('Weekend I go' → 'I went on the weekend'). Focus on past tense formation and basic article use would help.",
  q2: "Lower scores stem from minimal description, article omission ('I like park' → 'the park'), fragment or run-on structures ('Is small but comfortable'), and limited vocabulary. Building adjective use and subject–verb sentences would improve outcomes.",
  q3: "These answers scored lower because of conditional form errors (mixing 'will' / 'have' with hypotheticals, or 'I buy' instead of 'I would buy'), missing articles ('I want buy' → 'want to buy'), and unclear or incomplete ideas. Practice on second conditional and infinitive after 'would like/want' is recommended.",
};

// Per-answer drawer: Good Example = why score is higher / what's good; Needs follow-up = 3 recommended phrasings
const GOOD_ANSWER_DRAWER = {
  q1: {
    s03: "This answer scored highly because it uses regular past tense correctly (visited, helped), a clear time expression (Last weekend), and a compound sentence with two past-tense clauses. The structure shows control of both main and subordinate ideas and natural use of conjunctions.",
    s01: "Strong use of irregular past tense (went, played) and a coordinated clause (we played soccer) show good control. The answer is concise, on-topic, and avoids article or word-order errors, which supports the high score.",
    s08: "Correct past tense throughout (studied, practiced) and a clear time phrase (after lunch) give clarity. The variety of activities and accurate verb forms contribute to the high score.",
  },
  q2: {
    s03: "The response uses descriptive phrasing (small library, tall bookshelves, soft lighting) and a clear structure (I would describe … as …). Vocabulary like 'peaceful' and proper adjective placement support the high score.",
    s01: "Effective use of adjectives (quiet, beautiful, excellent) and a clear two-sentence structure with a reason (near the river, the coffee is excellent) explain the high score.",
    s04: "Sensory details (warm sand, blue water, sound of the waves) and parallel structure (The sand is …, the water is …) show strong descriptive skills and contribute to the score.",
  },
  q3: {
    s03: "Correct second conditional (If I had … I would start) and a clear, realistic idea with two clauses. The use of 'would' for hypothetical action and coherent logic support the high score.",
    s01: "Accurate second conditional form (If I had … I would travel … and then donate) and varied vocabulary (donate, charity) explain the high score.",
    s04: "Proper use of 'would' for hypotheticals (I would save … and use the rest to …) and clear structure with two parallel plans contribute to the high score.",
  },
};
const NEEDS_FOLLOWUP_SUGGESTIONS = {
  q1: {
    s02: [
      "I went to the shopping mall yesterday with my mother.",
      "Yesterday I went to the mall with my mother.",
      "Last weekend I went to a shopping mall with my mother.",
    ],
    s07: [
      "I went swimming on the weekend.",
      "On the weekend I went to the pool to swim.",
      "Last weekend I went to swim.",
    ],
  },
  q2: {
    s02: [
      "I like the park. It is very big and green.",
      "My favorite place is the park because it is big and green.",
      "The park is my favorite place; it is very big and green.",
    ],
    s05: [
      "The place is nice. I go there sometimes.",
      "My favorite place is nice, and I go there sometimes.",
      "It is a nice place and I sometimes go there.",
    ],
    s07: [
      "My favorite place is my room. It is small but comfortable.",
      "I like my room best. It is small but comfortable.",
      "My room is my favorite place—it is small but comfortable.",
    ],
  },
  q3: {
    s02: [
      "If I had a million dollars, I would buy a car and a big house.",
      "If I had that much money, I would buy a car and a big house.",
      "I would buy a car and a big house if I had a million dollars.",
    ],
    s05: [
      "If I had a million dollars, I would buy many games.",
      "If I had that much money, I would buy a lot of games.",
      "I would buy many games if I had a million dollars.",
    ],
    s07: [
      "If I had a million dollars, I would like to buy a new phone.",
      "I would want to buy a new phone if I had that much money.",
      "If I had the money, I would buy a new phone.",
    ],
  },
};

function UC01Panel() {
  const [selectedQ, setSelectedQ] = useState(QUESTIONS[0].id);
  const [answerTab, setAnswerTab] = useState("all");
  const [sortBy, setSortBy] = useState("score");
  const [selectedAnswer, setSelectedAnswer] = useState(null);
  const [answerDrawerOpen, setAnswerDrawerOpen] = useState(false);
  const q = QUESTIONS.find(qq => qq.id === selectedQ);
  const rawList = ANSWERS_BY_QUESTION[selectedQ] || [];
  const goodExamples = [...rawList].filter(a => a.eval === "ok").sort((a, b) => b.score - a.score).slice(0, 3);
  const needsFollowUp = [...rawList].filter(a => a.eval === "needs_followup").sort((a, b) => a.score - b.score).slice(0, 3);
  const listForTab =
    answerTab === "all"
      ? [...rawList].sort((a, b) => (sortBy === "score" ? b.score - a.score : a.name.localeCompare(b.name)))
      : answerTab === "good"
        ? goodExamples
        : needsFollowUp;
  const avgScore = rawList.length
    ? Math.round(rawList.reduce((sum, a) => sum + a.score, 0) / rawList.length)
    : null;

  const openAnswerDrawer = (a) => {
    setSelectedAnswer(a);
    setAnswerDrawerOpen(true);
  };
  const closeAnswerDrawer = () => {
    setAnswerDrawerOpen(false);
    setSelectedAnswer(null);
  };

  useEffect(() => {
    const onEscape = (e) => {
      if (e.key === "Escape" && answerDrawerOpen) closeAnswerDrawer();
    };
    document.addEventListener("keydown", onEscape);
    return () => document.removeEventListener("keydown", onEscape);
  }, [answerDrawerOpen]);

  const showAnswerDrawer = (answerTab === "good" || answerTab === "needs_followup");
  const goodDrawerText = selectedAnswer && selectedQ && GOOD_ANSWER_DRAWER[selectedQ]?.[selectedAnswer.studentId];
  const needsSuggestions = selectedAnswer && selectedQ && NEEDS_FOLLOWUP_SUGGESTIONS[selectedQ]?.[selectedAnswer.studentId];

  return (
    <div className="uc01-wrap">
      <div className="filter-row">
        <div className="field">
          <label className="field-label" htmlFor="question-select">AI Agent Question</label>
          <select
            id="question-select"
            className="select"
            value={selectedQ}
            onChange={e => { setSelectedQ(e.target.value); setAnswerTab("all"); closeAnswerDrawer(); }}
            aria-label="Select a question"
          >
            {QUESTIONS.map(qq => <option key={qq.id} value={qq.id}>{qq.text} · {qq.topic}</option>)}
          </select>
        </div>
      </div>

      <div className="tab-nav" role="tablist" aria-label="Answer view">
        {ANSWER_LIST_TABS.map(({ value, label }) => (
          <button
            key={value}
            role="tab"
            aria-selected={answerTab === value}
            className={`tab-item ${answerTab === value ? "tab-active" : ""}`}
            onClick={() => { setAnswerTab(value); closeAnswerDrawer(); }}
          >
            {label}
          </button>
        ))}
      </div>

      <p className="meta-text">
        Topic: <span className="text-emphasis">{q?.topic}</span>
        {" · "}{listForTab.length} response{listForTab.length !== 1 ? "s" : ""}
        {avgScore != null && (
          <> · Average score: <span className="text-emphasis">{avgScore}</span></>
        )}
      </p>

      <div className="table-container" role="table" aria-label="Student answers">
        <div className="table-header" role="row">
          <div className="table-cell table-cell-name" role="columnheader">Student</div>
          <div className="table-cell table-cell-answer" role="columnheader">Answer</div>
          <div className="table-cell table-cell-eval" role="columnheader">Evaluation</div>
          <div className="table-cell table-cell-score" role="columnheader">Score</div>
        </div>
        {listForTab.map((a) => (
          <div key={a.studentId} className="table-row" role="row" tabIndex={0}>
            <div className="table-cell table-cell-name" role="cell">
              <span className="text-medium">{a.name}</span>
            </div>
            <div
              className={`table-cell table-cell-answer ${showAnswerDrawer ? "table-cell-clickable" : ""}`}
              role="cell"
              onClick={showAnswerDrawer ? () => openAnswerDrawer(a) : undefined}
              onKeyDown={showAnswerDrawer ? (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openAnswerDrawer(a); } } : undefined}
            >
              {a.answer}
            </div>
            <div className="table-cell table-cell-eval" role="cell"><EvalBadge value={a.eval} /></div>
            <div className="table-cell table-cell-score" role="cell">
              <span className={`score ${a.score >= 80 ? "score-high" : a.score >= 60 ? "score-mid" : "score-low"}`}>
                {a.score}
              </span>
            </div>
          </div>
        ))}
      </div>

      <SectionCard
        variant="info"
        subtitle={answerTab === "all" ? "Class Summary" : "AI Summary"}
      >
        <p className="body-text">
          {answerTab === "all" && "View all responses for this question. Use Good Example for top 3 strong answers and Needs follow-up for 3 that need support."}
          {answerTab === "good" && (AI_SUMMARY_GOOD[selectedQ] ?? "These answers scored higher due to accurate grammar, clear structure, and topic-appropriate vocabulary.")}
          {answerTab === "needs_followup" && (AI_SUMMARY_NEEDS_FOLLOWUP[selectedQ] ?? "These answers scored lower due to grammar gaps, missing articles, or unclear structure. Targeted practice on the topic is recommended.")}
        </p>
      </SectionCard>

      {showAnswerDrawer && (
        <>
          {answerDrawerOpen && (
            <div
              className="drawer-backdrop"
              onClick={closeAnswerDrawer}
              role="presentation"
              aria-hidden="true"
            />
          )}
          <aside
            className={`drawer drawer-right ${answerDrawerOpen ? "drawer-open" : ""}`}
            role="dialog"
            aria-label={answerTab === "good" ? "Why this answer scored higher" : "Recommended phrasings"}
            aria-modal="true"
          >
            <div className="drawer-inner">
              <div className="drawer-header">
                <h3 className="drawer-title">
                  {selectedAnswer?.name ?? ""}
                  {selectedAnswer && (
                    <span className="drawer-subtitle">
                      {answerTab === "good" ? `Score: ${selectedAnswer.score} · Why it's strong` : "3 recommended phrasings"}
                    </span>
                  )}
                </h3>
                <button
                  type="button"
                  className="drawer-close"
                  onClick={closeAnswerDrawer}
                  aria-label="Close drawer"
                >
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                    <line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/>
                  </svg>
                </button>
              </div>
              <div className="drawer-body">
                {answerTab === "good" && (
                  <>
                    {selectedAnswer && <p className="drawer-caption">Original answer</p>}
                    {selectedAnswer && <blockquote className="drawer-quote">{selectedAnswer.answer}</blockquote>}
                    <p className="drawer-caption">AI Summary</p>
                    <p className="body-text">{goodDrawerText ?? "No detailed explanation available for this answer."}</p>
                  </>
                )}
                {answerTab === "needs_followup" && (
                  <>
                    {selectedAnswer && <p className="drawer-caption">Original answer</p>}
                    {selectedAnswer && <blockquote className="drawer-quote">{selectedAnswer.answer}</blockquote>}
                    <p className="drawer-caption">Three recommended phrasings</p>
                    <ol className="drawer-transcript-list">
                      {(needsSuggestions ?? []).map((s, idx) => (
                        <li key={idx} className="drawer-transcript-item">
                          <span className="drawer-transcript-index">{idx + 1}</span>
                          <span className="drawer-transcript-text">{s}</span>
                        </li>
                      ))}
                    </ol>
                    {(!needsSuggestions || needsSuggestions.length === 0) && (
                      <p className="body-text">No suggestions available for this answer.</p>
                    )}
                  </>
                )}
              </div>
            </div>
          </aside>
        </>
      )}
    </div>
  );
}

function formatErrorTypeLabel(type) {
  return type.replace(/_/g, " ").replace(/\b\w/g, l => l.toUpperCase());
}

// Split suggestion into main text and a "Label: rest" line (label shown as drawer-caption style)
function parseSuggestionLabel(suggestion) {
  const match = suggestion.match(/\s+(Remind students|Teach|Point out|Rule|Remind|Common):\s*(.+)$/);
  if (!match) return { main: suggestion, label: null, rest: null };
  const main = suggestion.slice(0, match.index).trim();
  const label = match[1] + ":";
  const rest = match[2].trim();
  return { main: main || null, label, rest: rest || null };
}

function UC03Panel() {
  const maxCount = Math.max(...ERRORS_UC03.map(e => e.count));
  const [selectedError, setSelectedError] = useState(null);
  const [uc03DrawerOpen, setUc03DrawerOpen] = useState(false);
  const [expandedAnswerIndex, setExpandedAnswerIndex] = useState(null);
  const [teachingAdviseDrawerOpen, setTeachingAdviseDrawerOpen] = useState(false);

  const openDrawer = (err) => {
    setSelectedError(err);
    setUc03DrawerOpen(true);
    setExpandedAnswerIndex(null);
  };
  const closeDrawer = () => {
    setUc03DrawerOpen(false);
    setSelectedError(null);
    setExpandedAnswerIndex(null);
  };
  const toggleAnswer = (idx) => {
    setExpandedAnswerIndex((prev) => (prev === idx ? null : idx));
  };

  useEffect(() => {
    const onEscape = (e) => {
      if (e.key === "Escape" && uc03DrawerOpen) closeDrawer();
    };
    document.addEventListener("keydown", onEscape);
    return () => document.removeEventListener("keydown", onEscape);
  }, [uc03DrawerOpen]);

  const badAnswers = (selectedError && UC03_ERROR_ANSWERS[selectedError.type]) || [];

  const openTeachingAdviseDrawer = () => setTeachingAdviseDrawerOpen(true);
  const closeTeachingAdviseDrawer = () => setTeachingAdviseDrawerOpen(false);

  const getTeachingOutlineHtml = () => {
    const parts = TEACHING_ADVISE_CONTENT.map(
      (section) =>
        `<section style="margin-bottom: 1.5rem;">
          <h3 style="font-size: 1.1rem; margin: 0 0 0.5rem 0; color: #1e293b;">${section.title}</h3>
          <p style="margin: 0 0 0.5rem 0; font-size: 0.9rem; line-height: 1.5; color: #334155;">${section.teachHow}</p>
          <p style="margin: 0 0 0.25rem 0; font-size: 0.8rem; font-weight: 600; color: #64748b;">Examples:</p>
          <ul style="margin: 0; padding-left: 1.25rem; font-size: 0.9rem; color: #334155;">${section.examples.map((ex) => `<li>${ex}</li>`).join("")}</ul>
        </section>`
    ).join("");
    return `<!DOCTYPE html><html><head><meta charset="utf-8"><title>Teaching Outline – Frequent Errors</title></head><body style="font-family: system-ui, sans-serif; max-width: 210mm; margin: 16px auto; padding: 16px;">${parts}</body></html>`;
  };

  const handleDownloadOutline = () => {
    const html = getTeachingOutlineHtml();
    const blob = new Blob([html], { type: "text/html;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "teaching-outline-frequent-errors.html";
    a.click();
    URL.revokeObjectURL(url);
  };

  const handlePrintOutline = () => {
    const html = getTeachingOutlineHtml();
    const win = window.open("", "_blank");
    win.document.write(html);
    win.document.close();
    win.focus();
    win.print();
    win.close();
  };

  return (
    <div className="uc03-wrap">
      <p className="meta-text">Analysis of 256 utterances across 32 students · Class 3-A</p>

      <div className="table-container table-container-uc03" role="table" aria-label="Frequent grammar errors">
        <div className="table-header" role="row">
          <div className="table-cell" style={{ flex: "0 0 168px" }} role="columnheader">Error Type</div>
          <div className="table-cell" style={{ flex: 1 }} role="columnheader">Frequency</div>
          <div className="table-cell" style={{ flex: "0 0 220px" }} role="columnheader">Example</div>
          <div className="table-cell" style={{ flex: "0 0 56px", textAlign: "right" }} role="columnheader">Count</div>
        </div>
        {ERRORS_UC03.map((err, i) => (
          <div
            key={i}
            className="table-row table-row-clickable"
            role="row"
            tabIndex={0}
            onClick={() => openDrawer(err)}
            onKeyDown={(e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openDrawer(err); } }}
          >
            <div className="table-cell" style={{ flex: "0 0 168px" }} role="cell">
              <span className="text-medium">{formatErrorTypeLabel(err.type)}</span>
              <span className="meta-small">{err.students} students</span>
            </div>
            <div className="table-cell" style={{ flex: 1 }} role="cell">
              <ProgressBar value={err.count} max={maxCount} variant={i < 2 ? "danger" : i < 4 ? "warning" : "primary"} />
            </div>
            <div className="table-cell" style={{ flex: "0 0 220px" }} role="cell">
              <code className="code-inline">{err.example}</code>
            </div>
            <div className="table-cell" style={{ flex: "0 0 56px", textAlign: "right" }} role="cell">
              <span className="text-large">{err.count}</span>
            </div>
          </div>
        ))}
      </div>

      <SectionCard variant="info" subtitle="Recommendation">
        <p className="body-text">
          Tense errors and article omissions account for 54% of all errors. A focused mini-lesson on "past tense markers" and "a/an/the basics" is recommended for the next class.
        </p>
      </SectionCard>
      <div className="teaching-advise-actions">
        <button type="button" className="btn btn-primary" onClick={openTeachingAdviseDrawer}>
          Teaching advise
        </button>
      </div>

      {uc03DrawerOpen && (
        <div
          className="drawer-backdrop"
          onClick={closeDrawer}
          role="presentation"
          aria-hidden="true"
        />
      )}
      <aside
        className={`drawer drawer-right ${uc03DrawerOpen ? "drawer-open" : ""}`}
        role="dialog"
        aria-label="Student answers with this error"
        aria-modal="true"
      >
        <div className="drawer-inner">
          <div className="drawer-header">
            <h3 className="drawer-title">
              {selectedError ? formatErrorTypeLabel(selectedError.type) : ""}
              {selectedError && (
                <span className="drawer-subtitle">{selectedError.count} occurrences · Students’ answers</span>
              )}
            </h3>
            <button
              type="button"
              className="drawer-close"
              onClick={closeDrawer}
              aria-label="Close drawer"
            >
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                <line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/>
              </svg>
            </button>
          </div>
          <div className="drawer-body">
            <p className="drawer-caption">Click an answer to expand AI teaching suggestion.</p>
            <h4 className="drawer-section-title">Answers</h4>
            <ul className="drawer-uc03-list">
              {badAnswers.map((item, idx) => (
                <li key={idx} className="drawer-uc03-item">
                  <button
                    type="button"
                    className="drawer-uc03-answer-trigger"
                    onClick={() => toggleAnswer(idx)}
                    aria-expanded={expandedAnswerIndex === idx}
                  >
                    <span className="drawer-uc03-trigger-content">
                      <span className="drawer-uc03-student-name">{item.name ?? "Student"}</span>
                      <span className="drawer-uc03-answer-text">"{item.answer}"</span>
                    </span>
                    <span className="drawer-uc03-chevron" aria-hidden="true">
                      {expandedAnswerIndex === idx ? "▼" : "▶"}
                    </span>
                  </button>
                  {expandedAnswerIndex === idx && (() => {
                    const { main, label, rest } = parseSuggestionLabel(item.suggestion);
                    return (
                      <div className="drawer-uc03-suggestion">
                        <span className="drawer-caption">AI teaching suggestion</span>
                        {main && <p className="body-text">{main}</p>}
                        {label && <span className="drawer-caption">{label}</span>}
                        {rest && <p className="body-text">{rest}</p>}
                      </div>
                    );
                  })()}
                </li>
              ))}
            </ul>
            {badAnswers.length === 0 && selectedError && (
              <p className="body-text">No sample answers for this error type.</p>
            )}
          </div>
        </div>
      </aside>

      {teachingAdviseDrawerOpen && (
        <div className="drawer-backdrop" onClick={closeTeachingAdviseDrawer} role="presentation" aria-hidden="true" />
      )}
      <aside
        className={`drawer drawer-right ${teachingAdviseDrawerOpen ? "drawer-open" : ""}`}
        role="dialog"
        aria-label="Teaching advise outline"
        aria-modal="true"
      >
        <div className="drawer-inner">
          <div className="drawer-header">
            <h3 className="drawer-title">
              Teaching advise
              <span className="drawer-subtitle">Top 3 error types · How to teach</span>
            </h3>
            <button
              type="button"
              className="drawer-close"
              onClick={closeTeachingAdviseDrawer}
              aria-label="Close drawer"
            >
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                <line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/>
              </svg>
            </button>
          </div>
          <div className="drawer-body">
            {TEACHING_ADVISE_CONTENT.map((section, idx) => (
              <section key={idx} className="teaching-advise-section">
                <h4 className="teaching-advise-title">{section.title}</h4>
                <p className="body-text teaching-advise-how">{section.teachHow}</p>
                <p className="drawer-caption">Examples</p>
                <ul className="teaching-advise-examples">
                  {section.examples.map((ex, i) => (
                    <li key={i}>{ex}</li>
                  ))}
                </ul>
              </section>
            ))}
          </div>
          <div className="drawer-footer">
            <button type="button" className="btn btn-secondary" onClick={handleDownloadOutline}>下載</button>
            <button type="button" className="btn btn-primary" onClick={handlePrintOutline}>列印</button>
          </div>
        </div>
      </aside>
    </div>
  );
}

function getRateByItem(retention, itemName) {
  const row = retention.find((r) => r.item === itemName);
  return row ? row.rate : null;
}

function UC04Panel() {
  const [selectedUnitId, setSelectedUnitId] = useState(UNITS_UC04[0].id);
  const [sortBy, setSortBy] = useState("used");
  const unit = UNITS_UC04.find((u) => u.id === selectedUnitId) || UNITS_UC04[0];
  const sortedRetention = [...unit.retention].sort((a, b) =>
    sortBy === "used" ? b.used - a.used : b.rate - a.rate
  );
  const attempts = unit.attempts && unit.attempts.length >= 2 ? unit.attempts : null;
  const firstAttempt = attempts ? attempts[0] : null;
  const lastAttempt = attempts ? attempts[attempts.length - 1] : null;

  return (
    <div>
      <div className="filter-row">
        <div className="field">
          <label className="field-label" htmlFor="unit-select-uc04">Unit</label>
          <select
            id="unit-select-uc04"
            className="select"
            value={selectedUnitId}
            onChange={(e) => setSelectedUnitId(e.target.value)}
            aria-label="Select unit"
          >
            {UNITS_UC04.map((u) => (
              <option key={u.id} value={u.id}>{u.name}</option>
            ))}
          </select>
        </div>
        <div className="field">
          <label className="field-label" htmlFor="sort-select-uc04">Sort by</label>
          <select
            id="sort-select-uc04"
            className="select"
            value={sortBy}
            onChange={(e) => setSortBy(e.target.value)}
            aria-label="Sort retention by used or accuracy"
          >
            <option value="used">Used</option>
            <option value="accuracy">Accuracy</option>
          </select>
        </div>
      </div>

      <p className="meta-text">Unit: <span className="text-emphasis">{unit.name}</span> · Class 3-A · Lesson Date: {unit.lessonDate}</p>

      <div className="table-container" role="table" aria-label="Retention check results">
        <div className="table-header" role="row">
          <div className="table-cell" style={{ flex: "0 0 192px" }} role="columnheader">Grammar Item</div>
          <div className="table-cell" style={{ flex: "0 0 72px", textAlign: "center" }} role="columnheader">Used</div>
          <div className="table-cell" style={{ flex: "0 0 72px", textAlign: "center" }} role="columnheader">Accurate</div>
          <div className="table-cell" style={{ flex: 1 }} role="columnheader">Accuracy</div>
        </div>
        {sortedRetention.map((item, i) => (
          <div key={i} className="table-row" role="row" tabIndex={0}>
            <div className="table-cell" style={{ flex: "0 0 192px" }} role="cell">
              <span className="text-medium">{item.item}</span>
            </div>
            <div className="table-cell" style={{ flex: "0 0 72px", textAlign: "center" }} role="cell">{item.used}</div>
            <div className="table-cell" style={{ flex: "0 0 72px", textAlign: "center" }} role="cell">
              <span className="score-high">{item.accurate}</span>
            </div>
            <div className="table-cell" style={{ flex: 1 }} role="cell">
              <ProgressBar value={item.rate} variant={item.rate >= 80 ? "success" : item.rate >= 60 ? "warning" : "danger"} />
            </div>
          </div>
        ))}
      </div>

      {attempts && firstAttempt && lastAttempt && (
        <SectionCard variant="info" subtitle="Practice comparison">
          <p className="meta-text uc04-chart-caption">
            First attempt ({firstAttempt.date}) vs Latest ({lastAttempt.date}) · Accuracy %
          </p>
          <div className="uc04-comparison-chart" role="figure" aria-label="Accuracy comparison between first and latest practice">
            {(lastAttempt.retention || []).map((row, i) => {
              const firstRate = getRateByItem(firstAttempt.retention, row.item);
              const lastRate = row.rate;
              const firstVal = firstRate != null ? firstRate : 0;
              const lastVal = lastRate != null ? lastRate : 0;
              return (
                <div key={i} className="uc04-comparison-row">
                  <div className="uc04-comparison-label">
                    <span className="text-medium">{row.item}</span>
                  </div>
                  <div className="uc04-comparison-bars">
                    <div className="uc04-bar-group">
                      <span className="uc04-bar-legend">1st</span>
                      <div className="uc04-bar-track">
                        <div
                          className="uc04-bar-fill uc04-bar-first"
                          style={{ width: `${firstVal}%` }}
                        />
                      </div>
                      <span className="uc04-bar-value">{firstRate != null ? firstRate : "—"}%</span>
                    </div>
                    <div className="uc04-bar-group">
                      <span className="uc04-bar-legend">Latest</span>
                      <div className="uc04-bar-track">
                        <div
                          className="uc04-bar-fill uc04-bar-latest"
                          style={{ width: `${lastVal}%` }}
                        />
                      </div>
                      <span className="uc04-bar-value">{lastRate != null ? lastRate : "—"}%</span>
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
        </SectionCard>
      )}

      <SectionCard variant="success" subtitle="Insight">
        <p className="body-text">{unit.insight}</p>
      </SectionCard>
    </div>
  );
}

function UC05Panel() {
  const [selectedStudentId, setSelectedStudentId] = useState("s02");
  const [dropdownOpen, setDropdownOpen] = useState(false);
  const [drawerOpen, setDrawerOpen] = useState(false);
  const [selectedError, setSelectedError] = useState(null);
  const [teachingAdviseDrawerOpen, setTeachingAdviseDrawerOpen] = useState(false);
  const dropdownRef = useRef(null);

  useEffect(() => {
    function handleClickOutside(e) {
      if (dropdownRef.current && !dropdownRef.current.contains(e.target)) setDropdownOpen(false);
    }
    document.addEventListener("mousedown", handleClickOutside);
    return () => document.removeEventListener("mousedown", handleClickOutside);
  }, []);

  useEffect(() => {
    function handleEscape(e) {
      if (e.key === "Escape" && drawerOpen) {
        setDrawerOpen(false);
        setSelectedError(null);
      }
    }
    document.addEventListener("keydown", handleEscape);
    return () => document.removeEventListener("keydown", handleEscape);
  }, [drawerOpen]);

  const p = STUDENT_PROFILES[selectedStudentId] || STUDENT_PROFILES.s02;
  const selectedStudent = STUDENTS.find((s) => s.id === selectedStudentId) || STUDENTS[1];

  const occurrences = selectedError
    ? (ERROR_OCCURRENCES[selectedError.type] || []).slice(0, Math.max(selectedError.count, 10))
    : [];

  const openDrawer = (err) => {
    setSelectedError(err);
    setDrawerOpen(true);
  };

  const closeDrawer = () => {
    setDrawerOpen(false);
    setSelectedError(null);
  };

  const openTeachingAdviseDrawer = () => setTeachingAdviseDrawerOpen(true);
  const closeTeachingAdviseDrawer = () => setTeachingAdviseDrawerOpen(false);

  const getTeachingOutlineHtml = () => {
    const sections = (p.repeatedErrors || []).map((err) => {
      const content = TEACHING_ADVISE_BY_ERROR_TYPE[err.type];
      if (!content) return `<section><h3>${err.type}</h3><p>No teaching notes for this error type.</p></section>`;
      const exList = content.examples.map((ex) => `<li>${ex}</li>`).join("");
      return `<section style="margin-bottom: 1.5rem;">
        <h3 style="font-size: 1.1rem; margin: 0 0 0.5rem 0; color: #1e293b;">${err.type}</h3>
        <p style="margin: 0 0 0.5rem 0; font-size: 0.9rem; line-height: 1.5; color: #334155;">${content.teachHow}</p>
        <p style="margin: 0 0 0.25rem 0; font-size: 0.8rem; font-weight: 600; color: #64748b;">Examples:</p>
        <ul style="margin: 0; padding-left: 1.25rem; font-size: 0.9rem; color: #334155;">${exList}</ul>
      </section>`;
    }).join("");
    const title = `Teaching outline – ${p.name}`;
    return `<!DOCTYPE html><html><head><meta charset="utf-8"><title>${title}</title></head><body style="font-family: system-ui, sans-serif; max-width: 210mm; margin: 16px auto; padding: 16px;"><h2 style="margin: 0 0 1rem 0;">${title}</h2><p style="font-size: 0.85rem; color: #64748b; margin: 0 0 1rem 0;">Repeated Errors · Teaching advise</p>${sections}</body></html>`;
  };

  const handleDownloadOutline = () => {
    const html = getTeachingOutlineHtml();
    const blob = new Blob([html], { type: "text/html;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `teaching-outline-${p.name.replace(/\s+/g, "-")}.html`;
    a.click();
    URL.revokeObjectURL(url);
  };

  const handlePrintOutline = () => {
    const html = getTeachingOutlineHtml();
    const win = window.open("", "_blank");
    win.document.write(html);
    win.document.close();
    win.focus();
    win.print();
    win.close();
  };

  return (
    <div className="uc05-wrap">
      <div className="student-select-row">
        <label className="field-label" htmlFor="student-select-label">生徒を選択</label>
        <div className="student-select-wrapper" ref={dropdownRef}>
          <button
            type="button"
            id="student-select-label"
            className="student-select-trigger"
            onClick={() => setDropdownOpen((v) => !v)}
            aria-expanded={dropdownOpen}
            aria-haspopup="listbox"
            aria-label="Select student"
          >
            <span className="avatar avatar-sm student-select-avatar" aria-hidden="true">
              {getInitials(selectedStudent.name)}
            </span>
            <span className="student-select-label">{selectedStudent.name}</span>
            <svg className="student-select-chevron" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true">
              <polyline points="6 9 12 15 18 9" />
            </svg>
          </button>
          {dropdownOpen && (
            <ul
              className="student-select-dropdown"
              role="listbox"
              aria-label="Student list"
            >
              {STUDENTS.map((s) => (
                <li
                  key={s.id}
                  role="option"
                  aria-selected={s.id === selectedStudentId}
                  className={`student-select-option ${s.id === selectedStudentId ? "student-select-option-active" : ""}`}
                  onClick={() => {
                    setSelectedStudentId(s.id);
                    setDropdownOpen(false);
                  }}
                >
                  <span className="avatar avatar-sm student-option-avatar" aria-hidden="true">
                    {getInitials(s.name)}
                  </span>
                  <span className="student-option-name">{s.name}</span>
                </li>
              ))}
            </ul>
          )}
        </div>
      </div>

      <div className="profile-header">
        <div className="avatar" aria-hidden="true">{getInitials(p.name)}</div>
        <div>
          <h3 className="profile-name">{p.name}</h3>
          <p className="meta-text" style={{ margin: 0 }}>Class 3-A · {p.sessions} sessions analyzed</p>
        </div>
      </div>

      <div className="grid-2col">
        <SectionCard subtitle="Frequent Expressions">
          <div className="chip-list">
            {p.frequentExpressions.map((expr, i) => (
              <code key={i} className="chip">{expr}</code>
            ))}
          </div>
        </SectionCard>

        <SectionCard subtitle="Improvement Trend">
          <SparkLine data={p.improvements} />
          <div className="sparkline-labels">
            {p.improvements.map((d, i) => (
              <span key={i} className="meta-small">{d.month}</span>
            ))}
          </div>
        </SectionCard>
      </div>

      <SectionCard subtitle="Repeated Errors">
        <div className="error-list">
          {p.repeatedErrors.map((err, i) => (
            <div
              key={i}
              className="error-row error-row-clickable"
              role="button"
              tabIndex={0}
              onClick={() => openDrawer(err)}
              onKeyDown={(e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openDrawer(err); } }}
              aria-label={`View ${err.count} transcript occurrences for ${err.type}`}
            >
              <div>
                <span className="text-medium">{err.type}</span>
                <span className="meta-small">{err.count} occurrences</span>
              </div>
              <TrendIndicator trend={err.trend} />
            </div>
          ))}
        </div>
      </SectionCard>

      <SectionCard variant="info" subtitle="AI Summary">
        <p className="body-text">{p.summary}</p>
      </SectionCard>
      <div className="teaching-advise-actions">
        <button type="button" className="btn btn-primary" onClick={openTeachingAdviseDrawer}>
          Teaching advise
        </button>
      </div>

      {/* Backdrop when drawer is open */}
      {drawerOpen && (
        <div
          className="drawer-backdrop"
          onClick={closeDrawer}
          role="presentation"
          aria-hidden="true"
        />
      )}

      {/* Right-side drawer: error transcript occurrences */}
      <aside
        className={`drawer drawer-right ${drawerOpen ? "drawer-open" : ""}`}
        role="dialog"
        aria-label="Error occurrences transcript"
        aria-modal="true"
      >
        <div className="drawer-inner">
          <div className="drawer-header">
            <h3 className="drawer-title">
              {selectedError ? selectedError.type : ""}
              {selectedError && (
                <span className="drawer-subtitle">{selectedError.count} occurrences</span>
              )}
            </h3>
            <button
              type="button"
              className="drawer-close"
              onClick={closeDrawer}
              aria-label="Close drawer"
            >
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                <line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/>
              </svg>
            </button>
          </div>
          <div className="drawer-body">
            <p className="drawer-caption">Transcript (sentences where this error appeared)</p>
            <ol className="drawer-transcript-list">
              {occurrences.map((text, idx) => (
                <li key={idx} className="drawer-transcript-item">
                  <span className="drawer-transcript-index">{idx + 1}</span>
                  <span className="drawer-transcript-text">{text}</span>
                </li>
              ))}
            </ol>
            {occurrences.length === 0 && selectedError && (
              <p className="body-text">No transcript occurrences for this error type.</p>
            )}
          </div>
        </div>
      </aside>

      {teachingAdviseDrawerOpen && (
        <div className="drawer-backdrop" onClick={closeTeachingAdviseDrawer} role="presentation" aria-hidden="true" />
      )}
      <aside
        className={`drawer drawer-right ${teachingAdviseDrawerOpen ? "drawer-open" : ""}`}
        role="dialog"
        aria-label="Teaching advise for repeated errors"
        aria-modal="true"
      >
        <div className="drawer-inner">
          <div className="drawer-header">
            <h3 className="drawer-title">
              Teaching advise
              <span className="drawer-subtitle">{p.name} · Repeated Errors</span>
            </h3>
            <button
              type="button"
              className="drawer-close"
              onClick={closeTeachingAdviseDrawer}
              aria-label="Close drawer"
            >
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                <line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/>
              </svg>
            </button>
          </div>
          <div className="drawer-body">
            {(p.repeatedErrors || []).length === 0 ? (
              <p className="body-text">No repeated errors for this student.</p>
            ) : (
              (p.repeatedErrors || []).map((err, idx) => {
                const content = TEACHING_ADVISE_BY_ERROR_TYPE[err.type];
                return (
                  <section key={idx} className="teaching-advise-section">
                    <h4 className="teaching-advise-title">{err.type}</h4>
                    {content ? (
                      <>
                        <p className="body-text teaching-advise-how">{content.teachHow}</p>
                        <p className="drawer-caption">Examples</p>
                        <ul className="teaching-advise-examples">
                          {content.examples.map((ex, i) => (
                            <li key={i}>{ex}</li>
                          ))}
                        </ul>
                      </>
                    ) : (
                      <p className="body-text">No teaching notes for this error type.</p>
                    )}
                  </section>
                );
              })
            )}
          </div>
          <div className="drawer-footer">
            <button type="button" className="btn btn-secondary" onClick={handleDownloadOutline}>下載</button>
            <button type="button" className="btn btn-primary" onClick={handlePrintOutline}>列印</button>
          </div>
        </div>
      </aside>
    </div>
  );
}

function getClassIdFromName(className) {
  const map = { "3-A": "class_3A", "3-B": "class_3B", "2-A": "class_2A" };
  return map[className] || null;
}

function UC06Panel() {
  const d = OVERVIEW_UC06;
  const maxVocab = Math.max(...d.classes.map(c => c.vocab));
  const [selectedClass, setSelectedClass] = useState(null);
  const [uc06DrawerOpen, setUc06DrawerOpen] = useState(false);
  const [expandedStudentId, setExpandedStudentId] = useState(null);
  const [growthMetric, setGrowthMetric] = useState("vocab");

  const openDrawer = (c) => {
    setSelectedClass(c);
    setUc06DrawerOpen(true);
    setExpandedStudentId(null);
  };
  const closeDrawer = () => {
    setUc06DrawerOpen(false);
    setSelectedClass(null);
    setExpandedStudentId(null);
  };
  const toggleStudent = (studentId) => {
    setExpandedStudentId((prev) => (prev === studentId ? null : studentId));
  };

  useEffect(() => {
    const onEscape = (e) => {
      if (e.key === "Escape" && uc06DrawerOpen) closeDrawer();
    };
    document.addEventListener("keydown", onEscape);
    return () => document.removeEventListener("keydown", onEscape);
  }, [uc06DrawerOpen]);

  const classId = selectedClass ? getClassIdFromName(selectedClass.name) : null;
  const classStudents = classId ? STUDENTS.filter((s) => s.classId === classId) : [];
  const maxClassVocab = classStudents.length > 0 ? Math.max(...classStudents.map((s) => STUDENT_PROFILES[s.id]?.vocab || 0)) : 0;

  return (
    <div className="uc06-wrap">
      <p className="meta-text">Semester overview · October 2025</p>

      <div className="table-container" role="table" aria-label="Class overview comparison">
        <div className="table-header" role="row">
          <div className="table-cell" style={{ flex: "0 0 72px" }} role="columnheader">Class</div>
          <div className="table-cell" style={{ flex: 1 }} role="columnheader">Vocabulary</div>
          <div className="table-cell" style={{ flex: 1 }} role="columnheader">Grammar Stability</div>
          <div className="table-cell" style={{ flex: "0 0 96px", textAlign: "center" }} role="columnheader">Avg Turns</div>
          <div className="table-cell" style={{ flex: 1 }} role="columnheader">Participation</div>
        </div>
        {d.classes.map((c, i) => (
          <div
            key={i}
            className="table-row table-row-clickable"
            role="row"
            tabIndex={0}
            onClick={() => openDrawer(c)}
            onKeyDown={(e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openDrawer(c); } }}
          >
            <div className="table-cell" style={{ flex: "0 0 72px" }} role="cell">
              <span className="text-large">{c.name}</span>
            </div>
            <div className="table-cell" style={{ flex: 1 }} role="cell">
              <ProgressBar value={c.vocab} max={maxVocab} variant="primary" />
            </div>
            <div className="table-cell" style={{ flex: 1 }} role="cell">
              <ProgressBar value={c.grammarStability} variant={c.grammarStability >= 70 ? "success" : "warning"} />
            </div>
            <div className="table-cell" style={{ flex: "0 0 96px", textAlign: "center" }} role="cell">
              <span className="text-medium">{c.avgTurns}</span>
            </div>
            <div className="table-cell" style={{ flex: 1 }} role="cell">
              <ProgressBar value={c.participation} variant="primary" />
            </div>
          </div>
        ))}
      </div>

      <SectionCard subtitle="Class Growth Comparison">
        <div className="filter-row" style={{ marginBottom: "var(--spacing-4)" }}>
          <div className="field">
            <label className="field-label" htmlFor="growth-metric-select">Metric</label>
            <select
              id="growth-metric-select"
              className="select"
              value={growthMetric}
              onChange={(e) => setGrowthMetric(e.target.value)}
              aria-label="Select metric for growth chart"
            >
              <option value="vocab">Vocabulary</option>
              <option value="grammarStability">Grammar Stability</option>
              <option value="avgTurns">Avg Turns</option>
              <option value="participation">Participation</option>
            </select>
          </div>
        </div>
        <ClassGrowthChart classes={d.classes} metric={growthMetric} width={600} height={300} />
      </SectionCard>

      <SectionCard variant="info" subtitle="Grade-Level Insight">
        <p className="body-text">
          ・ Class 3-A leads in vocabulary range and participation.
          <br />
          ・ Class 3-B may benefit from more speaking opportunities (lower avg turns).
          <br />
          ・ Grade 2 shows stronger grammar stability despite smaller vocabulary, suggesting solid foundational instruction.
        </p>
      </SectionCard>

      {uc06DrawerOpen && (
        <div className="drawer-backdrop" onClick={closeDrawer} role="presentation" aria-hidden="true" />
      )}
      <aside
        className={`drawer drawer-right ${uc06DrawerOpen ? "drawer-open" : ""}`}
        role="dialog"
        aria-label="Class students"
        aria-modal="true"
      >
        <div className="drawer-inner">
          <div className="drawer-header">
            <h3 className="drawer-title">
              {selectedClass ? selectedClass.name : ""}
              {selectedClass && <span className="drawer-subtitle">Students</span>}
            </h3>
            <button
              type="button"
              className="drawer-close"
              onClick={closeDrawer}
              aria-label="Close drawer"
            >
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                <line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/>
              </svg>
            </button>
          </div>
          <div className="drawer-body">
            <ul className="drawer-uc06-student-list">
              {classStudents.map((student) => {
                const profile = STUDENT_PROFILES[student.id];
                if (!profile) return null;
                const isExpanded = expandedStudentId === student.id;
                return (
                  <li key={student.id} className="drawer-uc06-student-item">
                    <button
                      type="button"
                      className="drawer-uc06-student-trigger"
                      onClick={() => toggleStudent(student.id)}
                      aria-expanded={isExpanded}
                    >
                      <span className="drawer-uc06-student-name">{profile.name}</span>
                      <span className="drawer-uc03-chevron" aria-hidden="true">
                        {isExpanded ? "▼" : "▶"}
                      </span>
                    </button>
                    {isExpanded && (
                      <div className="drawer-uc06-student-stats">
                        <div className="drawer-uc06-stat-row">
                          <span className="drawer-uc06-stat-label">Vocabulary</span>
                          <div className="drawer-uc06-stat-value">
                            <ProgressBar value={profile.vocab} max={maxClassVocab || 400} variant="primary" />
                            <span className="drawer-uc06-stat-number">{profile.vocab}</span>
                          </div>
                        </div>
                        <div className="drawer-uc06-stat-row">
                          <span className="drawer-uc06-stat-label">Grammar Stability</span>
                          <div className="drawer-uc06-stat-value">
                            <ProgressBar value={profile.grammarStability} max={100} variant={profile.grammarStability >= 70 ? "success" : "warning"} />
                            <span className="drawer-uc06-stat-number">{profile.grammarStability}%</span>
                          </div>
                        </div>
                        <div className="drawer-uc06-stat-row">
                          <span className="drawer-uc06-stat-label">Avg Turns</span>
                          <span className="drawer-uc06-stat-number">{profile.avgTurns}</span>
                        </div>
                        <div className="drawer-uc06-stat-row">
                          <span className="drawer-uc06-stat-label">Participation</span>
                          <div className="drawer-uc06-stat-value">
                            <ProgressBar value={profile.participation} max={100} variant="primary" />
                            <span className="drawer-uc06-stat-number">{profile.participation}%</span>
                          </div>
                        </div>
                      </div>
                    )}
                  </li>
                );
              })}
            </ul>
            {classStudents.length === 0 && selectedClass && (
              <p className="body-text">No students found for this class.</p>
            )}
          </div>
        </div>
      </aside>
    </div>
  );
}

// ─── Use Case Config ─────────────────────────────────────────
const USE_CASES = [
  { id: "uc06", code: "UC-06", label: "Overview", component: UC06Panel },
  { id: "uc01", code: "UC-01", label: "Answer List", component: UC01Panel },
  { id: "uc03", code: "UC-03", label: "Frequent Errors", component: UC03Panel },
  { id: "uc04", code: "UC-04", label: "Unit Check", component: UC04Panel },
  { id: "uc05", code: "UC-05", label: "Individual Student", component: UC05Panel },
];

// ─── Main App ────────────────────────────────────────────────
export default function TeachingCompass() {
  const [activeUC, setActiveUC] = useState("uc01");
  const [chatInput, setChatInput] = useState("");
  const [chatMessages, setChatMessages] = useState([
    { role: "system", text: "Welcome to teaching-compass-poc-v2. Ask me anything about your students' learning data." },
  ]);
  const [selectedClass, setSelectedClass] = useState("class_3A");
  const [loading, setLoading] = useState(false);
  const chatEndRef = useRef(null);
  const chatMessagesRef = useRef(null);
  const uc = USE_CASES.find(u => u.id === activeUC);

  const handleChat = (msg) => {
    const text = msg || chatInput;
    if (!text.trim()) return;
    setChatMessages(prev => [...prev, { role: "user", text }]);
    setChatInput("");
    setLoading(true);

    setTimeout(() => {
      let response = "";
      let targetUC = activeUC;
      if (/answer|response|reply|show all/i.test(text)) { targetUC = "uc01"; response = "Showing all student answers. I've loaded the Answer List view."; }
      else if (/good|example|best/i.test(text)) { targetUC = "uc01"; response = "Open the Answer List and use the Good Example tab for top student answers."; }
      else if (/error|mistake|wrong|frequent/i.test(text)) { targetUC = "uc03"; response = "I've analyzed the most frequent grammar errors."; }
      else if (/retention|used|taught|practice/i.test(text)) { targetUC = "uc04"; response = "Here's how well students retained what was taught."; }
      else if (/student|individual|hana|profile/i.test(text)) { targetUC = "uc05"; response = "Loading the individual student profile."; }
      else if (/overview|compare|class|grade|trend/i.test(text)) { targetUC = "uc06"; response = "Here's the class and grade-level overview."; }
      else { response = "I've prepared the relevant data. You can also use the tabs to explore different views."; }

      setActiveUC(targetUC);
      setChatMessages(prev => [...prev, { role: "assistant", text: response }]);
      setLoading(false);
    }, 800);
  };

  useEffect(() => {
    // Scroll to bottom when messages change or loading state changes
    const scrollToBottom = () => {
      // Use a small delay to ensure DOM is fully updated, especially for loading states
      setTimeout(() => {
        if (chatMessagesRef.current) {
          // Scroll the container to bottom immediately for better UX
          chatMessagesRef.current.scrollTop = chatMessagesRef.current.scrollHeight;
        } else if (chatEndRef.current) {
          // Fallback to scrollIntoView
          chatEndRef.current.scrollIntoView({ behavior: "smooth", block: "end" });
        }
      }, 50);
    };
    scrollToBottom();
  }, [chatMessages, loading]);

  const ActivePanel = uc.component;

  return (
    <div className="app-root">
      {/* ── Header ── */}
      <header className="app-header" role="banner">
        <div className="header-left">
          <div className="logo-mark" aria-hidden="true">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
              <circle cx="12" cy="12" r="10"/><polygon points="16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88" fill="currentColor" stroke="none"/>
            </svg>
          </div>
          <div>
            <h1 className="logo-text">teaching-compass-poc-v2</h1>
            <span className="logo-sub">LANGX Intelligence</span>
          </div>
        </div>
        <div className="header-right">
          <div className="avatar avatar-sm" aria-label="Teacher profile">T</div>
        </div>
      </header>

      {/* Sidebar: Chat - Outside app-layout, positioned on the left */}
      <aside className="sidebar" role="complementary" aria-label="Chat assistant">
        <div className="sidebar-header">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"><path d="M21 15a2 2 0 01-2 2H7l-4 4V5a2 2 0 012-2h14a2 2 0 012 2z"/></svg>
          <span className="text-medium">AI Chat</span>
        </div>

        <div className="chat-messages" ref={chatMessagesRef} role="log" aria-label="Chat history" aria-live="polite">
          {chatMessages.map((msg, i) => (
            <div key={i} className={`chat-bubble chat-${msg.role}`}>
              {msg.text}
            </div>
          ))}
          {loading && (
            <div className="skeleton-group" aria-label="Loading response">
              <Skeleton width="80%" height={12} />
              <Skeleton width="60%" height={12} />
            </div>
          )}
          <div ref={chatEndRef} />
        </div>

        <div className="chat-suggestions">
          <span className="field-label">Suggestions</span>
          <div className="suggestion-list">
            {CHAT_SUGGESTIONS.map((s, i) => (
              <button
                key={i}
                className="btn btn-ghost btn-xs"
                onClick={() => handleChat(s)}
                aria-label={`Suggest: ${s}`}
              >{s}</button>
            ))}
          </div>
        </div>

        <div className="chat-input-area">
          <label htmlFor="chat-input" className="sr-only">Type your question</label>
          <input
            id="chat-input"
            className="input"
            type="text"
            value={chatInput}
            onChange={e => setChatInput(e.target.value)}
            onKeyDown={e => e.key === "Enter" && handleChat()}
            placeholder="Ask a question..."
            aria-label="Chat input"
          />
          <button
            className="btn btn-primary btn-icon"
            onClick={() => handleChat()}
            aria-label="Send message"
            disabled={!chatInput.trim()}
          >
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
              <line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/>
            </svg>
          </button>
        </div>
      </aside>

      {/* ── Main Layout ── */}
      <div className="app-layout">
        {/* Main Content (Platform: page title area → filter/tabs → content) */}
        <main className="main-content" role="main">
          {/* Page title area (title + class select) */}
          <div className="page-title-area">
            <h2 className="page-title">{uc.label}</h2>
            <div className="field-inline">
              <label htmlFor="class-select" className="sr-only">Select class</label>
              <select
                id="class-select"
                className="select select-sm"
                value={selectedClass}
                onChange={e => setSelectedClass(e.target.value)}
              >
                {CLASSES.map(c => <option key={c.id} value={c.id}>{c.name} ({c.students}人)</option>)}
              </select>
            </div>
          </div>

          {/* Tab Navigation (filter-row style) */}
          <nav className="tab-nav" role="tablist" aria-label="Analysis views">
            {USE_CASES.map(u => (
              <button
                key={u.id}
                role="tab"
                aria-selected={activeUC === u.id}
                aria-controls={`panel-${u.id}`}
                className={`tab-item ${activeUC === u.id ? "tab-active" : ""}`}
                onClick={() => setActiveUC(u.id)}
              >
                {u.label}
              </button>
            ))}
          </nav>

          {/* Panel (white surface, subtle border) */}
          <section
            className="panel"
            id={`panel-${uc.id}`}
            role="tabpanel"
            aria-label={uc.label}
          >
            <div className="panel-body">
              <ActivePanel />
            </div>
          </section>

          {/* Architecture Footer */}
          <footer className="arch-note" role="contentinfo">
            <span className="arch-icon" aria-hidden="true">i</span>
            <p className="body-text">
              <span className="text-medium">Architecture: </span>
              Chat UI → Plan Generator (LLM) → SQL Generator → BigQuery/DuckDB → Insight Generator (LLM). Two-stage loading with lazy turn_data fetch. Raw text restricted for LLM input (max 50 utterances / 10K chars).
            </p>
          </footer>
        </main>
      </div>

      {/* ── Design System Styles (EQU / Platform Style Reference) ── */}
      <style>{`
        /* ═══ Design Tokens (all-variables.css + Platform Style Reference) ═══ */
        :root {
          /* EQU brand (primary, buttons, active) */
          --colors-equ-blue-1: #fcfdfe;
          --colors-equ-blue-2: #f5fafe;
          --colors-equ-blue-3: #eaf3fc;
          --colors-equ-blue-5: #c8e3fd;
          --colors-equ-blue-9: #033256;
          --colors-equ-blue-10: #022037;
          --colors-equ-blue-11: #011727;
          /* Semantic: error / destructive */
          --colors-equ-red-3: #feeaec;
          --colors-equ-red-5: #fecfd3;
          --colors-equ-red-9: #f45475;
          --colors-equ-red-11: #c82752;
          /* Neutral (slate scale - light canvas, white surfaces) */
          --colors-slate-1: #fcfcfd;
          --colors-slate-2: #f9f9fb;
          --colors-slate-3: #f0f0f3;
          --colors-slate-4: #e8e8ec;
          --colors-slate-5: #e0e1e6;
          --colors-slate-6: #d9d9e0;
          --colors-slate-7: #cdced6;
          --colors-slate-8: #b9bbc6;
          --colors-slate-9: #8b8d98;
          --colors-slate-10: #80838d;
          --colors-slate-11: #60646c;
          --colors-slate-12: #1c2024;
          /* Semantic status (soft badges) */
          --colors-green-3: #e6f6eb;
          --colors-green-5: #c4e8d1;
          --colors-green-9: #30a46c;
          --colors-green-11: #218358;
          --colors-amber-3: #fff7c2;
          --colors-amber-5: #fbe577;
          --colors-amber-9: #ffc53d;
          --colors-amber-11: #ab6400;
          --colors-red-3: #feebec;
          --colors-red-5: #ffcdce;
          --colors-red-9: #e5484d;
          --colors-red-11: #ce2c31;
          --colors-violet-3: #f4f0fe;
          --colors-violet-5: #e1d9ff;
          --colors-violet-9: #6e56cf;
          /* Aliases for components */
          --colors-neutral-1: var(--colors-slate-1);
          --colors-neutral-2: var(--colors-slate-2);
          --colors-neutral-3: var(--colors-slate-3);
          --colors-neutral-4: var(--colors-slate-4);
          --colors-neutral-5: var(--colors-slate-5);
          --colors-neutral-7: var(--colors-slate-9);
          --colors-neutral-9: var(--colors-slate-11);
          --colors-neutral-11: var(--colors-slate-11);
          --colors-neutral-12: var(--colors-slate-12);
          --colors-blue-3: var(--colors-equ-blue-3);
          --colors-blue-5: var(--colors-equ-blue-5);
          --colors-blue-9: var(--colors-equ-blue-9);
          --colors-blue-11: var(--colors-equ-blue-11);

          /* Spacing - 8pt grid */
          --spacing-1: 4px;
          --spacing-2: 8px;
          --spacing-3: 12px;
          --spacing-4: 16px;
          --spacing-5: 24px;
          --spacing-6: 32px;
          --spacing-7: 40px;
          --spacing-8: 48px;
          --spacing-9: 64px;

          /* Radius (subtle, minimal shadow) */
          --radius-1: 4px;
          --radius-2: 6px;
          --radius-3: 8px;
          --radius-4: 12px;
          --radius-full: 9999px;

          /* Typography - Noto Sans JP per design system */
          --typography-font-family: 'Noto Sans JP', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
          --typography-font-size-1: 11px;
          --typography-font-size-2: 12px;
          --typography-font-size-3: 13px;
          --typography-font-size-4: 14px;
          --typography-font-size-5: 16px;
          --typography-font-size-6: 18px;
          --typography-font-size-7: 20px;

          --tokens-space-button-height-1: 28px;
          --tokens-space-button-height-2: 32px;
          --tokens-space-button-height-3: 36px;
          --tokens-space-button-height-4: 40px;
          --tokens-space-table-cell-min-height-3: 48px;
          --tokens-space-table-cell-padding-1: 8px 12px;
          --tokens-space-table-cell-padding-2: 10px 16px;
          --tokens-space-table-cell-padding-3: 12px 16px;
          --tokens-space-menu-item-height-1: 32px;
          --tokens-space-menu-item-height-2: 36px;

          --app-header-height: 65px;
        }

        /* ═══ Reset & Base (Platform: light gray canvas, low noise) ═══ */
        * { box-sizing: border-box; margin: 0; padding: 0; }
        
        .app-root {
          min-height: 100vh;
          background: var(--colors-slate-2);
          font-family: var(--typography-font-family);
          font-size: var(--typography-font-size-4);
          color: var(--colors-slate-11);
          line-height: 1.5;
        }

        .sr-only {
          position: absolute; width: 1px; height: 1px;
          padding: 0; margin: -1px; overflow: hidden;
          clip: rect(0,0,0,0); border: 0;
        }

        /* ═══ Header (white surface, subtle border) ═══ */
        .app-header {
          background: var(--colors-slate-1);
          border-bottom: 1px solid var(--colors-slate-4);
          padding: var(--spacing-3) var(--spacing-5);
          min-height: var(--app-header-height);
          display: flex;
          align-items: center;
          justify-content: space-between;
          position: sticky;
          top: 0;
          z-index: 50;
        }
        .header-left { display: flex; align-items: center; gap: var(--spacing-3); }
        .header-right { display: flex; align-items: center; gap: var(--spacing-3); }
        
        .logo-mark {
          width: var(--spacing-6);
          height: var(--spacing-6);
          border-radius: var(--radius-3);
          background: var(--colors-equ-blue-9);
          color: var(--colors-slate-1);
          display: flex;
          align-items: center;
          justify-content: center;
        }
        .logo-text {
          font-size: var(--typography-font-size-5);
          font-weight: 700;
          color: var(--colors-slate-12);
          letter-spacing: -0.01em;
          line-height: 1.2;
        }
        .logo-sub {
          font-size: var(--typography-font-size-1);
          color: var(--colors-slate-9);
          font-weight: 500;
        }

        /* ═══ Layout ═══ */
        .app-layout {
          max-width: 1280px;
          margin: 0 auto;
          padding: 0 0 var(--spacing-5) 0;
          margin-left: 320px;
          min-height: calc(100vh - var(--app-header-height));
        }

        /* ═══ Sidebar / Chat (white surface, subtle border) ═══ */
        .sidebar {
          background: var(--colors-slate-1);
          border-radius: 0;
          border: 1px solid var(--colors-slate-4);
          border-left: none;
          border-top: none;
          border-right: 1px solid var(--colors-slate-4);
          box-shadow: none;
          display: flex;
          flex-direction: column;
          height: calc(100vh - var(--app-header-height));
          position: fixed;
          left: 0;
          top: var(--app-header-height);
          width: 320px;
          overflow: hidden;
          z-index: 10;
        }
        .sidebar-header {
          padding: var(--spacing-2) var(--spacing-4);
          border-bottom: 1px solid var(--colors-slate-3);
          display: flex;
          align-items: center;
          gap: var(--spacing-2);
          color: var(--colors-slate-11);
        }
        .chat-messages {
          flex: 1;
          overflow-y: auto;
          padding: var(--spacing-3);
          display: flex;
          flex-direction: column;
          align-items: flex-start;
          justify-content: flex-start;
          gap: var(--spacing-2);
        }
        .chat-bubble {
          box-sizing: content-box;
          max-width: 88%;
          padding: var(--spacing-3) var(--spacing-4);
          border-radius: var(--radius-4);
          font-size: var(--typography-font-size-3);
          line-height: 1.55;
        }
        .chat-system {
          background-color: rgba(255, 255, 255, 1);
          color: rgba(102, 102, 102, 1);
          align-self: flex-start;
          border-bottom-left-radius: var(--radius-1);
        }
        .chat-user {
          background: var(--colors-equ-blue-3);
          color: var(--colors-slate-12);
          align-self: flex-end;
          border-bottom-right-radius: var(--radius-1);
        }
        .chat-assistant {
          background: var(--colors-slate-3);
          color: var(--colors-slate-11);
          align-self: flex-start;
          border-bottom-left-radius: var(--radius-1);
        }
        .chat-suggestions {
          padding: var(--spacing-3);
          border-top: 1px solid var(--colors-neutral-3);
        }
        .suggestion-list {
          display: flex;
          flex-direction: column;
          gap: var(--spacing-1);
          margin-top: var(--spacing-2);
        }
        .chat-input-area {
          padding: var(--spacing-3);
          border-top: 1px solid var(--colors-neutral-3);
          display: flex;
          gap: var(--spacing-2);
        }

        /* ═══ Main Content ═══ */
        .main-content {
          width: 100%;
          max-width: 1440px;
          min-width: 0;
          padding: 4px 32px;
        }

        /* ═══ Page title area (fixed below header when scrolling) ═══ */
        .page-title-area {
          position: sticky;
          top: var(--app-header-height);
          z-index: 40;
          margin-bottom: var(--spacing-4);
          padding: var(--spacing-4) 0;
          background: var(--colors-slate-2);
          border-bottom: 1px solid var(--colors-slate-4);
          display: flex;
          justify-content: space-between;
          align-items: center;
        }
        .page-title {
          font-size: var(--typography-font-size-7);
          font-weight: 700;
          color: var(--colors-slate-12);
          margin: 0;
          letter-spacing: -0.02em;
        }

        /* ═══ Tab Navigation (filter row style) ═══ */
        .tab-nav {
          display: flex;
          gap: 4px;
          margin-bottom: var(--spacing-4);
          overflow-x: auto;
        }
        .tab-item {
          padding: var(--spacing-2) var(--spacing-4);
          border-radius: var(--radius-3);
          border: 1px solid var(--colors-slate-4);
          background: var(--colors-slate-1);
          color: var(--colors-slate-9);
          font-size: var(--typography-font-size-3);
          font-weight: 500;
          cursor: pointer;
          white-space: nowrap;
          transition: border-color 0.15s ease, color 0.15s ease, background 0.15s ease;
        }
        .tab-item:hover {
          border-color: var(--colors-equ-blue-5);
          color: var(--colors-equ-blue-9);
        }
        .tab-item:focus-visible {
          outline: 2px solid var(--colors-equ-blue-9);
          outline-offset: 2px;
        }
        .tab-active {
          border-color: var(--colors-equ-blue-9);
          background: var(--colors-equ-blue-3);
          color: var(--colors-equ-blue-9);
          font-weight: 600;
        }

        /* ═══ Panel (white surface, subtle border, minimal shadow) ═══ */
        .panel {
          background: var(--colors-slate-1);
          border-radius: var(--radius-4);
          border: 1px solid var(--colors-slate-4);
          overflow: hidden;
          box-shadow: none;
        }
        .panel-body {
          padding: var(--spacing-5);
        }

        /* ═══ Buttons ═══ */
        .btn {
          display: inline-flex;
          align-items: center;
          justify-content: center;
          gap: var(--spacing-2);
          border: 1px solid transparent;
          border-radius: var(--radius-2);
          font-family: inherit;
          font-size: var(--typography-font-size-3);
          font-weight: 500;
          cursor: pointer;
          transition: all 0.15s ease;
          height: var(--tokens-space-button-height-2);
          padding: 0 var(--spacing-4);
        }
        .btn:focus-visible {
          outline: 2px solid var(--colors-equ-blue-9);
          outline-offset: 2px;
        }
        .btn:disabled {
          opacity: 0.4;
          cursor: not-allowed;
        }

        .btn-primary {
          background: var(--colors-equ-blue-9);
          color: var(--colors-slate-1);
          border-color: var(--colors-equ-blue-9);
        }
        .btn-primary:hover:not(:disabled) { background: var(--colors-equ-blue-10); }
        .btn-primary:active:not(:disabled) { transform: scale(0.98); }

        .btn-secondary {
          background: var(--colors-slate-2);
          color: var(--colors-slate-12);
          border: 1px solid var(--colors-slate-5);
        }
        .btn-secondary:hover:not(:disabled) { background: var(--colors-slate-3); border-color: var(--colors-slate-6); }
        .btn-secondary:active:not(:disabled) { transform: scale(0.98); }

        .btn-ghost {
          background: transparent;
          color: var(--colors-slate-11);
          border: 1px solid var(--colors-slate-4);
        }
        .btn-ghost:hover:not(:disabled) {
          background: var(--colors-slate-3);
          border-color: var(--colors-slate-5);
        }

        .btn-xs {
          height: auto;
          padding: var(--spacing-1) var(--spacing-2);
          font-size: var(--typography-font-size-1);
          text-align: left;
          line-height: 1.4;
          border-radius: var(--radius-2);
        }

        .btn-icon {
          width: var(--tokens-space-button-height-3);
          height: var(--tokens-space-button-height-3);
          padding: 0;
          border-radius: var(--radius-3);
        }

        /* ═══ Form Elements ═══ */
        .select {
          padding: var(--spacing-2) var(--spacing-3);
          border-radius: var(--radius-2);
          border: 1.5px solid var(--colors-slate-4);
          font-family: inherit;
          font-size: var(--typography-font-size-3);
          color: var(--colors-slate-11);
          background: var(--colors-slate-1);
          cursor: pointer;
          outline: none;
          transition: border-color 0.15s ease;
        }
        .select:focus-visible {
          border-color: var(--colors-equ-blue-9);
          outline: 2px solid var(--colors-equ-blue-3);
        }
        .select-sm { padding: var(--spacing-1) var(--spacing-3); }
        #class-select {
          color: var(--colors-slate-12);
        }

        .input {
          flex: 1;
          padding: var(--spacing-2) var(--spacing-3);
          border-radius: var(--radius-3);
          border: 1.5px solid var(--colors-slate-4);
          font-family: inherit;
          font-size: var(--typography-font-size-3);
          color: var(--colors-slate-11);
          background: var(--colors-slate-1);
          outline: none;
          transition: border-color 0.15s ease;
        }
        .input:focus-visible {
          border-color: var(--colors-equ-blue-9);
          outline: 2px solid var(--colors-equ-blue-3);
        }
        .input::placeholder { color: var(--colors-slate-9); }

        .field { display: flex; flex-direction: column; gap: var(--spacing-2); height: fit-content; }
        .field-label {
          font-size: var(--typography-font-size-1);
          font-weight: 600;
          color: var(--colors-slate-9);
          text-transform: uppercase;
          letter-spacing: 0.06em;
        }

        .toggle-group {
          display: flex;
          flex-wrap: wrap;
          gap: var(--spacing-1);
          background: var(--colors-slate-3);
          border-radius: var(--radius-3);
          padding-left: 2px;
          padding-right: 2px;
          height: 39px;
        }
        .toggle-item {
          padding: 0 var(--spacing-3);
          border-radius: var(--radius-2);
          border: none;
          background: transparent;
          font-family: inherit;
          font-size: var(--typography-font-size-3);
          font-weight: 500;
          color: var(--colors-slate-9);
          cursor: pointer;
          transition: all 0.15s ease;
          margin-top: 1px;
          margin-bottom: 1px;
          height: 100%;
          box-sizing: border-box;
        }
        .toggle-item:focus-visible {
          outline: 2px solid var(--colors-equ-blue-9);
          outline-offset: 1px;
        }
        .toggle-active {
          background: var(--colors-slate-1);
          color: var(--colors-slate-12);
          box-shadow: 0 1px 2px rgba(0,0,0,0.05);
        }

        /* ═══ Filter Row ═══ */
        .filter-row {
          display: flex;
          gap: var(--spacing-4);
          margin-bottom: var(--spacing-5);
          align-items: flex-end;
          flex-wrap: wrap;
        }
        .filter-row .field:first-child { flex: 1; min-width: 200px; }
        .filter-row .select { width: 100%; }

        /* ═══ Student Select (UC-05 dropdown with avatar + name) ═══ */
        .student-select-row {
          display: flex;
          flex-direction: column;
          gap: var(--spacing-2);
          margin-bottom: var(--spacing-5);
          max-width: 280px;
        }
        .student-select-wrapper {
          position: relative;
        }
        .student-select-trigger {
          display: flex;
          align-items: center;
          gap: var(--spacing-3);
          width: 100%;
          padding: var(--spacing-2) var(--spacing-3);
          border-radius: var(--radius-3);
          border: 1.5px solid var(--colors-slate-4);
          background: var(--colors-slate-1);
          font-family: inherit;
          font-size: var(--typography-font-size-3);
          color: var(--colors-slate-11);
          cursor: pointer;
          text-align: left;
          transition: border-color 0.15s ease;
        }
        .student-select-trigger:hover {
          border-color: var(--colors-slate-5);
        }
        .student-select-trigger:focus-visible {
          outline: 2px solid var(--colors-equ-blue-9);
          outline-offset: 2px;
        }
        .student-select-avatar {
          flex-shrink: 0;
        }
        .student-select-label {
          flex: 1;
          font-weight: 500;
          color: var(--colors-slate-12);
        }
        .student-select-chevron {
          flex-shrink: 0;
          color: var(--colors-slate-9);
          transition: transform 0.2s ease;
        }
        .student-select-trigger[aria-expanded="true"] .student-select-chevron {
          transform: rotate(180deg);
        }
        .student-select-dropdown {
          position: absolute;
          top: 100%;
          left: 0;
          right: 0;
          margin: var(--spacing-1) 0 0 0;
          padding: var(--spacing-1);
          background: var(--colors-slate-1);
          border: 1px solid var(--colors-slate-4);
          border-radius: var(--radius-3);
          box-shadow: 0 4px 12px rgba(0,0,0,0.08);
          list-style: none;
          max-height: 280px;
          overflow-y: auto;
          z-index: 20;
        }
        .student-select-option {
          display: flex;
          align-items: center;
          gap: var(--spacing-3);
          padding: var(--spacing-2) var(--spacing-3);
          border-radius: var(--radius-2);
          cursor: pointer;
          transition: background 0.1s ease;
        }
        .student-select-option:hover {
          background: var(--colors-slate-2);
        }
        .student-select-option-active {
          background: var(--colors-equ-blue-3);
          color: var(--colors-equ-blue-9);
        }
        .student-select-option-active .student-option-name {
          font-weight: 600;
          color: var(--colors-equ-blue-9);
        }
        .student-option-avatar {
          flex-shrink: 0;
        }
        .student-option-name {
          font-size: var(--typography-font-size-3);
          color: var(--colors-slate-12);
        }

        /* ═══ Table (comfortable row height, subtle hover, soft badges) ═══ */
        .table-container {
          border: 1px solid var(--colors-slate-4);
          border-radius: var(--radius-3);
          overflow: hidden;
          margin-bottom: var(--spacing-5);
        }
        .table-header {
          display: flex;
          background: var(--colors-slate-2);
          border-bottom: 1px solid var(--colors-slate-4);
        }
        .table-header .table-cell {
          font-size: var(--typography-font-size-1);
          font-weight: 600;
          color: var(--colors-slate-9);
          text-transform: uppercase;
          letter-spacing: 0.06em;
        }
        .table-row {
          display: flex;
          border-bottom: 1px solid var(--colors-slate-3);
          transition: background 0.1s ease;
          align-items: center;
        }
        .table-row:last-child { border-bottom: none; }
        .table-row:hover { background: var(--colors-slate-2); }
        .table-row:focus-visible {
          outline: 2px solid var(--colors-equ-blue-9);
          outline-offset: -2px;
        }
        .table-row-clickable { cursor: pointer; }
        .table-row-clickable:hover { background: var(--colors-slate-3); }
        .table-cell {
          padding: var(--tokens-space-table-cell-padding-2);
          min-height: var(--tokens-space-table-cell-min-height-3);
          display: flex;
          align-items: center;
          font-size: var(--typography-font-size-3);
          color: var(--colors-slate-11);
          line-height: 1.5;
        }
        .table-container-uc03 .table-cell {
          flex-direction: column;
          justify-content: flex-start;
          align-items: flex-start;
        }
        .table-cell-name { flex: 0 0 140px; }
        .table-cell-answer { flex: 1; }
        .table-cell-clickable {
          cursor: pointer;
          text-decoration: underline;
          text-underline-offset: 2px;
        }
        .table-cell-clickable:hover { color: var(--colors-equ-blue-11); }
        .table-cell-eval { flex: 0 0 128px; padding-left: 0 !important; }
        .table-cell-score { flex: 0 0 56px; justify-content: flex-end; }

        /* ═══ Badges ═══ */
        .badge {
          display: inline-block;
          padding: 2px var(--spacing-3);
          border-radius: var(--radius-full);
          font-size: var(--typography-font-size-1);
          font-weight: 600;
          letter-spacing: 0.01em;
          border: 1px solid;
          white-space: nowrap;
        }
        .badge-success {
          background: var(--colors-green-3);
          color: var(--colors-green-9);
          border-color: var(--colors-green-5);
        }
        .badge-warning {
          background: var(--colors-amber-3);
          color: var(--colors-amber-11);
          border-color: var(--colors-amber-5);
        }
        .badge-danger {
          background: var(--colors-red-3);
          color: var(--colors-red-9);
          border-color: var(--colors-red-5);
        }
        .badge-accent {
          background: var(--colors-violet-3);
          color: var(--colors-violet-9);
          border-color: var(--colors-violet-5);
        }

        /* ═══ Scores ═══ */
        .score { font-weight: 700; font-size: var(--typography-font-size-3); }
        .score-high { color: var(--colors-green-9); }
        .score-mid { color: var(--colors-amber-9); }
        .score-low { color: var(--colors-red-9); }

        /* ═══ Trend ═══ */
        .trend { font-size: var(--typography-font-size-2); font-weight: 600; }
        .trend-positive { color: var(--colors-green-9); }
        .trend-neutral { color: var(--colors-amber-9); }
        .trend-negative { color: var(--colors-red-9); }

        /* ═══ Progress Bar ═══ */
        .progress-container {
          display: flex;
          align-items: center;
          gap: var(--spacing-2);
          width: 100%;
        }
        .progress-track {
          flex: 1;
          background: var(--colors-neutral-3);
          border-radius: var(--radius-full);
          height: 6px;
          overflow: hidden;
        }
        .progress-fill {
          height: 100%;
          border-radius: var(--radius-full);
          transition: width 0.6s cubic-bezier(0.4, 0, 0.2, 1);
        }
        .progress-success { background: var(--colors-green-9); }
        .progress-warning { background: var(--colors-amber-9); }
        .progress-danger { background: var(--colors-red-9); }
        .progress-label {
          font-size: var(--typography-font-size-2);
          font-weight: 600;
          color: var(--colors-neutral-9);
          min-width: 36px;
          text-align: right;
        }

        /* ═══ Section Cards (insight blocks) ═══ */
        .section-card {
          border-radius: var(--radius-3);
          border: 1px solid var(--colors-slate-4);
          overflow: hidden;
          margin-bottom: var(--spacing-4);
        }
        .section-card-header {
          padding: var(--spacing-3) var(--spacing-4);
          display: flex;
          flex-direction: column;
          gap: var(--spacing-1);
        }
        .section-card-subtitle {
          font-size: var(--typography-font-size-1);
          font-weight: 600;
          text-transform: uppercase;
          letter-spacing: 0.06em;
          color: var(--colors-slate-9);
        }
        .section-card-title {
          font-size: var(--typography-font-size-4);
          font-weight: 600;
          color: var(--colors-slate-12);
        }
        .section-card-body {
          padding: 0 var(--spacing-4) var(--spacing-4);
        }
        .section-card-info { background: var(--colors-equ-blue-3); border-color: var(--colors-equ-blue-5); }
        .section-card-info .section-card-subtitle { color: var(--colors-equ-blue-9); }
        .section-card-warning { background: var(--colors-amber-3); border-color: var(--colors-amber-5); }
        .section-card-warning .section-card-subtitle { color: var(--colors-amber-11); }
        .section-card-success { background: var(--colors-green-3); border-color: var(--colors-green-5); }
        .section-card-success .section-card-subtitle { color: var(--colors-green-9); }

        .uc04-chart-caption { margin: 0 0 var(--spacing-4) 0; }
        .uc04-comparison-chart {
          display: flex;
          flex-direction: column;
          gap: var(--spacing-4);
        }
        .uc04-comparison-row {
          display: flex;
          flex-direction: column;
          gap: var(--spacing-2);
        }
        .uc04-comparison-label {
          font-size: var(--typography-font-size-3);
          color: var(--colors-slate-11);
        }
        .uc04-comparison-bars {
          display: flex;
          gap: var(--spacing-6);
          flex-wrap: wrap;
        }
        .uc04-bar-group {
          display: flex;
          align-items: center;
          gap: var(--spacing-2);
          min-width: 0;
          flex: 1;
          max-width: 280px;
        }
        .uc04-bar-legend {
          flex-shrink: 0;
          font-size: var(--typography-font-size-1);
          font-weight: 600;
          color: var(--colors-slate-9);
          width: 36px;
        }
        .uc04-bar-track {
          flex: 1;
          height: 20px;
          background: var(--colors-slate-3);
          border-radius: var(--radius-2);
          overflow: hidden;
          min-width: 80px;
        }
        .uc04-bar-fill {
          height: 100%;
          border-radius: var(--radius-2);
          transition: width 0.3s ease;
        }
        .uc04-bar-first {
          background: var(--colors-slate-6);
        }
        .uc04-bar-latest {
          background: var(--colors-equ-blue-9);
        }
        .uc04-bar-value {
          flex-shrink: 0;
          font-size: var(--typography-font-size-2);
          font-weight: 600;
          color: var(--colors-slate-12);
          min-width: 32px;
          text-align: right;
        }

        /* ═══ Example Cards (UC-02) ═══ */
        .card-list { display: flex; flex-direction: column; gap: var(--spacing-3); }
        .example-card {
          padding: var(--spacing-4);
          border-radius: var(--radius-3);
          border: 1px solid var(--colors-slate-4);
          border-left: 3px solid var(--colors-equ-blue-9);
          background: var(--colors-slate-1);
          transition: box-shadow 0.15s ease;
        }
        .example-card:hover { box-shadow: 0 1px 4px rgba(0,0,0,0.04); }
        .example-card:focus-visible {
          outline: 2px solid var(--colors-equ-blue-9);
          outline-offset: 2px;
        }
        .example-card-top { margin-bottom: var(--spacing-3); }
        .example-card-meta { display: flex; align-items: center; gap: var(--spacing-2); }
        .example-quote {
          font-size: var(--typography-font-size-4);
          font-style: italic;
          color: var(--colors-slate-12);
          line-height: 1.6;
          padding: var(--spacing-3);
          background: var(--colors-slate-2);
          border-radius: var(--radius-2);
          margin: 0 0 var(--spacing-3) 0;
          border: none;
        }
        .example-context {
          font-size: var(--typography-font-size-2);
          color: var(--colors-slate-9);
          line-height: 1.5;
        }

        /* ═══ Profile (UC-05) ═══ */
        .profile-header {
          display: flex;
          align-items: center;
          gap: var(--spacing-4);
          padding: var(--spacing-4);
          background: var(--colors-equ-blue-3);
          border-radius: var(--radius-3);
          margin-bottom: var(--spacing-5);
        }
        .avatar {
          width: var(--spacing-8);
          height: var(--spacing-8);
          border-radius: var(--radius-full);
          background: var(--colors-equ-blue-9);
          color: var(--colors-slate-1);
          display: flex;
          align-items: center;
          justify-content: center;
          font-size: var(--typography-font-size-5);
          font-weight: 700;
          flex-shrink: 0;
        }
        .avatar-sm {
          width: var(--spacing-6);
          height: var(--spacing-6);
          font-size: var(--typography-font-size-2);
          background: var(--colors-slate-4);
          color: var(--colors-slate-11);
        }
        .profile-name {
          font-size: var(--typography-font-size-5);
          font-weight: 700;
          color: var(--colors-slate-12);
        }
        .grid-2col {
          display: grid;
          grid-template-columns: 1fr 1fr;
          gap: var(--spacing-4);
          margin-bottom: var(--spacing-4);
        }
        .chip-list { display: flex; flex-direction: column; gap: var(--spacing-2); }
        .chip {
          display: block;
          padding: var(--spacing-2) var(--spacing-3);
          background: var(--colors-slate-2);
          border-radius: var(--radius-2);
          font-size: var(--typography-font-size-3);
          font-family: 'SF Mono', 'Fira Code', monospace;
          color: var(--colors-slate-11);
        }
        .sparkline { display: block; }
        .sparkline-labels {
          display: flex;
          justify-content: space-between;
          margin-top: var(--spacing-1);
        }
        .class-growth-chart {
          width: 100%;
          overflow-x: auto;
          margin-top: var(--spacing-4);
        }
        .class-growth-chart-svg {
          display: block;
          max-width: 100%;
        }
        .class-growth-chart-legend {
          display: flex;
          gap: var(--spacing-4);
          margin-top: var(--spacing-4);
          flex-wrap: wrap;
        }
        .class-growth-chart-legend-item {
          display: flex;
          align-items: center;
          gap: var(--spacing-2);
        }
        .class-growth-chart-legend-color {
          width: 12px;
          height: 12px;
          border-radius: var(--radius-1);
          flex-shrink: 0;
        }
        .class-growth-chart-legend-label {
          font-size: var(--typography-font-size-2);
          font-weight: 600;
          color: var(--colors-slate-12);
        }
        .error-list { display: flex; flex-direction: column; }
        .error-row {
          display: flex;
          justify-content: space-between;
          align-items: center;
          padding: var(--spacing-3) 0;
          border-bottom: 1px solid var(--colors-slate-3);
        }
        .error-row:last-child { border-bottom: none; }
        .error-row > div { display: flex; flex-direction: column; gap: 2px; }
        .error-row-clickable {
          cursor: pointer;
          transition: background 0.15s ease;
        }
        .error-row-clickable:hover {
          background: var(--colors-slate-2);
        }
        .error-row-clickable:focus-visible {
          outline: 2px solid var(--colors-equ-blue-9);
          outline-offset: -2px;
        }

        /* ═══ Right-side Drawer (error transcript occurrences) ═══ */
        .uc05-wrap { position: relative; }
        .drawer-backdrop {
          position: fixed;
          inset: 0;
          background: rgba(0,0,0,0.2);
          z-index: 100;
          animation: drawer-fadeIn 0.2s ease;
        }
        .drawer {
          position: fixed;
          top: 0;
          right: 0;
          width: 420px;
          max-width: 100%;
          height: 100vh;
          z-index: 101;
          background: var(--colors-slate-1);
          border-left: 1px solid var(--colors-slate-4);
          box-shadow: -4px 0 24px rgba(0,0,0,0.08);
          transform: translateX(100%);
          transition: transform 0.25s ease;
          overflow: hidden;
          display: flex;
          flex-direction: column;
        }
        .drawer.drawer-open {
          transform: translateX(0);
        }
        .drawer-inner {
          display: flex;
          flex-direction: column;
          height: 100%;
          overflow: hidden;
        }
        .drawer-header {
          display: flex;
          align-items: flex-start;
          justify-content: space-between;
          gap: var(--spacing-3);
          padding: var(--spacing-5);
          border-bottom: 1px solid var(--colors-slate-3);
          flex-shrink: 0;
        }
        .drawer-title {
          font-size: var(--typography-font-size-5);
          font-weight: 700;
          color: var(--colors-slate-12);
          margin: 0;
          display: flex;
          flex-direction: column;
          gap: var(--spacing-1);
        }
        .drawer-subtitle {
          font-size: var(--typography-font-size-2);
          font-weight: 500;
          color: var(--colors-slate-9);
        }
        .drawer-close {
          display: flex;
          align-items: center;
          justify-content: center;
          width: 36px;
          height: 36px;
          padding: 0;
          border: none;
          border-radius: var(--radius-2);
          background: transparent;
          color: var(--colors-slate-11);
          cursor: pointer;
          transition: background 0.15s ease, color 0.15s ease;
        }
        .drawer-close:hover {
          background: var(--colors-slate-3);
          color: var(--colors-slate-12);
        }
        .drawer-close:focus-visible {
          outline: 2px solid var(--colors-equ-blue-9);
          outline-offset: 2px;
        }
        .drawer-body {
          flex: 1;
          overflow-y: auto;
          padding: var(--spacing-5);
        }
        .drawer-footer {
          flex-shrink: 0;
          display: flex;
          gap: var(--spacing-3);
          padding: var(--spacing-5);
          border-top: 1px solid var(--colors-slate-3);
          background: var(--colors-slate-1);
        }
        .teaching-advise-actions {
          margin-bottom: var(--spacing-5);
        }
        .teaching-advise-section {
          margin-bottom: var(--spacing-6);
        }
        .teaching-advise-section:last-child { margin-bottom: 0; }
        .teaching-advise-title {
          font-size: var(--typography-font-size-4);
          font-weight: 700;
          color: var(--colors-slate-12);
          margin: 0 0 var(--spacing-2) 0;
        }
        .teaching-advise-how {
          margin: 0 0 var(--spacing-3) 0;
        }
        .teaching-advise-examples {
          margin: 0;
          padding-left: var(--spacing-5);
          font-size: var(--typography-font-size-3);
          color: var(--colors-slate-11);
          line-height: 1.5;
        }
        .drawer-caption {
          font-size: var(--typography-font-size-2);
          color: var(--colors-slate-9);
          margin: 0 0 var(--spacing-4) 0;
        }
        .drawer-section-title {
          font-size: var(--typography-font-size-3);
          font-weight: 600;
          color: var(--colors-slate-12);
          margin: 0 0 var(--spacing-3) 0;
        }
        .drawer-quote {
          margin: 0 0 var(--spacing-4) 0;
          padding: var(--spacing-3);
          background: var(--colors-slate-2);
          border-left: 3px solid var(--colors-slate-5);
          border-radius: var(--radius-2);
          font-size: var(--typography-font-size-3);
          color: var(--colors-slate-11);
          line-height: 1.5;
        }
        .drawer-transcript-list {
          list-style: none;
          padding: 0;
          margin: 0;
          display: flex;
          flex-direction: column;
          gap: var(--spacing-3);
        }
        .drawer-transcript-item {
          display: flex;
          gap: var(--spacing-3);
          align-items: flex-start;
          padding: var(--spacing-3);
          background: var(--colors-slate-2);
          border-radius: var(--radius-3);
          border: 1px solid var(--colors-slate-3);
          font-size: var(--typography-font-size-3);
          color: var(--colors-slate-11);
          line-height: 1.5;
        }
        .drawer-transcript-index {
          flex-shrink: 0;
          font-weight: 600;
          color: var(--colors-slate-9);
          min-width: 20px;
        }
        .drawer-transcript-text {
          flex: 1;
        }
        .drawer-uc03-list {
          list-style: none;
          padding: 0;
          margin: 0;
          display: flex;
          flex-direction: column;
          gap: var(--spacing-2);
        }
        .drawer-uc03-item {
          border: 1px solid var(--colors-slate-4);
          border-radius: var(--radius-3);
          overflow: hidden;
          background: var(--colors-slate-1);
        }
        .drawer-uc03-answer-trigger {
          width: 100%;
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: var(--spacing-3);
          padding: var(--spacing-3) var(--spacing-4);
          border: none;
          background: transparent;
          cursor: pointer;
          text-align: left;
          font-size: var(--typography-font-size-3);
          color: var(--colors-slate-11);
          line-height: 1.5;
          transition: background 0.15s ease;
        }
        .drawer-uc03-answer-trigger:hover {
          background: var(--colors-slate-2);
        }
        .drawer-uc03-answer-trigger:focus-visible {
          outline: 2px solid var(--colors-equ-blue-9);
          outline-offset: -2px;
        }
        .drawer-uc03-trigger-content {
          flex: 1;
          display: flex;
          flex-direction: column;
          align-items: flex-start;
          gap: var(--spacing-1);
          min-width: 0;
        }
        .drawer-uc03-student-name {
          font-size: var(--typography-font-size-2);
          font-weight: 600;
          color: var(--colors-slate-12);
        }
        .drawer-uc03-answer-text {
          font-size: var(--typography-font-size-3);
          color: var(--colors-slate-11);
          text-align: left;
        }
        .drawer-uc03-chevron {
          flex-shrink: 0;
          font-size: var(--typography-font-size-2);
          color: var(--colors-slate-8);
        }
        .drawer-uc03-suggestion {
          padding: var(--spacing-3) var(--spacing-4);
          border-top: 1px solid var(--colors-slate-3);
          background: var(--colors-slate-2);
        }
        .drawer-uc03-suggestion .drawer-caption {
          margin-bottom: var(--spacing-2);
        }
        .drawer-uc03-suggestion .drawer-caption:not(:first-child) {
          margin-top: var(--spacing-3);
        }
        .drawer-uc06-student-list {
          list-style: none;
          padding: 0;
          margin: 0;
          display: flex;
          flex-direction: column;
          gap: var(--spacing-2);
        }
        .drawer-uc06-student-item {
          border: 1px solid var(--colors-slate-4);
          border-radius: var(--radius-3);
          overflow: hidden;
          background: var(--colors-slate-1);
        }
        .drawer-uc06-student-trigger {
          width: 100%;
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: var(--spacing-3);
          padding: var(--spacing-3) var(--spacing-4);
          border: none;
          background: transparent;
          cursor: pointer;
          text-align: left;
          font-size: var(--typography-font-size-3);
          color: var(--colors-slate-11);
          line-height: 1.5;
          transition: background 0.15s ease;
        }
        .drawer-uc06-student-trigger:hover {
          background: var(--colors-slate-2);
        }
        .drawer-uc06-student-trigger:focus-visible {
          outline: 2px solid var(--colors-equ-blue-9);
          outline-offset: -2px;
        }
        .drawer-uc06-student-name {
          flex: 1;
          font-size: var(--typography-font-size-3);
          font-weight: 600;
          color: var(--colors-slate-12);
        }
        .drawer-uc06-student-stats {
          padding: var(--spacing-3) var(--spacing-4);
          border-top: 1px solid var(--colors-slate-3);
          background: var(--colors-slate-2);
          display: flex;
          flex-direction: column;
          gap: var(--spacing-3);
        }
        .drawer-uc06-stat-row {
          display: flex;
          align-items: center;
          gap: var(--spacing-3);
        }
        .drawer-uc06-stat-label {
          flex: 0 0 120px;
          font-size: var(--typography-font-size-2);
          font-weight: 600;
          color: var(--colors-slate-9);
        }
        .drawer-uc06-stat-value {
          flex: 1;
          display: flex;
          align-items: center;
          gap: var(--spacing-2);
          min-width: 0;
        }
        .drawer-uc06-stat-number {
          flex-shrink: 0;
          font-size: var(--typography-font-size-2);
          font-weight: 600;
          color: var(--colors-slate-12);
          min-width: 48px;
          text-align: right;
        }
        @keyframes drawer-fadeIn {
          from { opacity: 0; }
          to { opacity: 1; }
        }

        /* ═══ Architecture Note ═══ */
        .arch-note {
          margin-top: var(--spacing-4);
          padding: var(--spacing-3) var(--spacing-4);
          background: var(--colors-slate-1);
          border-radius: var(--radius-3);
          border: 1px solid var(--colors-slate-4);
          display: flex;
          gap: var(--spacing-3);
          align-items: flex-start;
        }
        .arch-icon {
          width: var(--spacing-5);
          height: var(--spacing-5);
          min-width: var(--spacing-5);
          border-radius: var(--radius-2);
          background: var(--colors-equ-blue-3);
          color: var(--colors-equ-blue-9);
          display: flex;
          align-items: center;
          justify-content: center;
          font-size: var(--typography-font-size-2);
          font-weight: 700;
        }

        /* ═══ Utility Text ═══ */
        .text-medium { font-weight: 500; color: var(--colors-slate-12); }
        .text-emphasis { font-weight: 600; color: var(--colors-equ-blue-9); }
        .text-large { font-size: var(--typography-font-size-5); font-weight: 700; color: var(--colors-slate-12); }
        .meta-text { font-size: var(--typography-font-size-2); color: var(--colors-slate-9); margin-bottom: var(--spacing-4); }
        .meta-small { font-size: var(--typography-font-size-1); color: var(--colors-slate-9); display: block; }
        .body-text { font-size: var(--typography-font-size-3); color: var(--colors-slate-11); line-height: 1.6; }
        .code-inline {
          font-size: var(--typography-font-size-2);
          font-family: 'SF Mono', 'Fira Code', monospace;
          color: var(--colors-slate-11);
          background: var(--colors-slate-2);
          padding: var(--spacing-1) var(--spacing-2);
          border-radius: var(--radius-1);
        }

        /* ═══ Skeleton Loading ═══ */
        .skeleton {
          background: linear-gradient(90deg, var(--colors-slate-3) 25%, var(--colors-slate-2) 50%, var(--colors-slate-3) 75%);
          background-size: 200% 100%;
          animation: shimmer 1.5s ease infinite;
          border-radius: var(--radius-2);
        }
        .skeleton-group { display: flex; flex-direction: column; gap: var(--spacing-2); padding: var(--spacing-3); }
        @keyframes shimmer { 0% { background-position: 200% 0; } 100% { background-position: -200% 0; } }

        /* ═══ Empty State ═══ */
        .empty-state {
          text-align: center;
          padding: var(--spacing-9) var(--spacing-5);
        }
        .empty-title {
          font-size: var(--typography-font-size-5);
          font-weight: 600;
          color: var(--colors-slate-12);
          margin-bottom: var(--spacing-2);
        }
        .empty-description {
          font-size: var(--typography-font-size-3);
          color: var(--colors-slate-9);
          margin-bottom: var(--spacing-5);
        }

        /* ═══ Progress bar primary (EQU) ═══ */
        .progress-primary { background: var(--colors-equ-blue-9); }

        /* ═══ Scrollbar ═══ */
        ::-webkit-scrollbar { width: 4px; }
        ::-webkit-scrollbar-track { background: transparent; }
        ::-webkit-scrollbar-thumb { background: var(--colors-slate-5); border-radius: var(--radius-full); }
      `}</style>
    </div>
  );
}
