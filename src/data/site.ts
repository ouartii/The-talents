/* Centrale gegevens van Zwemschool The Talents. Pas hier contactgegevens, menu en teksten aan. */
import type { IconName } from './icons';

export const SITE = {
  name: 'Zwemschool The Talents',
  domain: 'https://the-talents.nl',
  phone: '+31627088616',
  phoneLabel: '06 27 088 616',
  email: 'info@the-talents.nl',
  street: 'Snelliuslaan 1',
  postalCode: '1171 CZ',
  city: 'Badhoevedorp',
  address: 'Snelliuslaan 1, 1171 CZ Badhoevedorp',
  facebook: 'https://www.facebook.com/p/Zwemschool-The-Talents-100063959853827/',
  instagram: 'https://www.instagram.com/zwemschool_the_talents/',
  whatsapp: 'https://wa.me/31627088616',
  reviews: 'https://www.google.com/search?q=reviews+voor+zwemschool+the+talents',
  maps: 'https://www.google.com/maps/search/?api=1&query=Snelliuslaan+1+1171+CZ+Badhoevedorp',
  tagline: 'Wij kiezen voor kwaliteit! Jij ook?',
} as const;

/** Alle pagina's met hun URL (gelijk aan de oude WordPress-site). */
export const ROUTES = {
  home: '/',
  inschrijven: '/inschrijven/',
  tarieven: '/tarieven/',
  betaalmomenten: '/betaalmomenten/',
  rooster: '/rooster/',
  doelgroepen: '/doelgroepen/',
  zwemAbc: '/zwem-abc/',
  peuterzwemmen: '/peuterzwemmen/',
  specifiek: '/specifieke-doelgroepen/',
  regulier: '/regulier/',
  turbo: '/turbo-zwemmen/',
  vakantie: '/vakantie-zwemmen/',
  contact: '/contact/',
  proefles: '/aanmelden-proefles/',
  voorwaarden: '/algemene-voorwaarden/',
  privacy: '/privacyverklaring-zwemschool-the-talents/',
} as const;
export type RouteKey = keyof typeof ROUTES;
export const VOORWAARDEN_DOCX = '/downloads/Voorwaarden-deelname-ABC-pakketten.docx';

export interface SubItem { href: string; title: string; text: string; icon: IconName }
export interface NavItem { label: string; href?: string; children?: SubItem[] }

export const NAV: NavItem[] = [
  { label: 'Home', href: ROUTES.home },
  {
    label: 'Doelgroepen',
    children: [
      { href: ROUTES.doelgroepen, title: 'Alle doelgroepen', text: 'Leren zwemmen met vertrouwen', icon: 'grid' },
      { href: ROUTES.zwemAbc, title: 'Zwem-ABC', text: 'Diploma A, B en C', icon: 'abc' },
      { href: ROUTES.peuterzwemmen, title: 'Peuterzwemmen', text: 'Vanaf 3,5 jaar', icon: 'child' },
      { href: ROUTES.specifiek, title: 'Specifieke doelgroepen', text: 'Zwemvaardigheid, snorkelen, speciaal onderwijs', icon: 'mask' },
    ],
  },
  {
    label: 'Zwemlespakketten',
    children: [
      { href: ROUTES.regulier, title: 'Regulier', text: '45 minuten, op eigen tempo', icon: 'wave' },
      { href: ROUTES.turbo, title: 'Turbo zwemmen', text: 'Versneld met diplomagarantie', icon: 'bolt' },
      { href: ROUTES.vakantie, title: 'Vakantie zwemmen', text: 'Intensief in de schoolvakanties', icon: 'sun' },
    ],
  },
  {
    label: 'Tarieven',
    children: [
      { href: ROUTES.tarieven, title: 'Tarieven', text: 'Alle pakketten en prijzen', icon: 'euro' },
      { href: ROUTES.betaalmomenten, title: 'Betaalmomenten', text: 'Lesgeld per blok', icon: 'cal' },
    ],
  },
  { label: 'Rooster', href: ROUTES.rooster },
  { label: 'Contact', href: ROUTES.contact },
];

/* ---------------------------------------------------------------- prijzen */
export interface Price {
  title: string;
  description: string;
  amount: string;
  per: string;
  alternatives?: string[];
  features: string[];
  flag?: string;
  highlight?: boolean;
  /** kleur van de bovenrand */
  accent?: string;
  download?: boolean;
}
const EXCL = 'Excl. €30 inschrijfkosten';
const BLOK = 'U betaalt per blok dat kan bestaan uit 10, 11 of 12 lessen.';

export const PRICES = {
  abc: {
    title: 'Zwemles ABC regulier', flag: 'Meest voordelig', highlight: true,
    description: `Meest voordelige pakket, inclusief periodieke ontwikkelrapportage. ${BLOK}`,
    amount: '€17', per: 'per les van 45 min',
    alternatives: ['€22 per les van 60 min', '€34 per les van 90 min'],
    features: ['Vanaf 5 jaar', '10, 11 of 12 zwemlessen per zwemblok', 'Volg de ontwikkeling online', EXCL],
  },
  strippenkaart: {
    title: 'Zwemles strippenkaart', accent: 'var(--blue)',
    description: 'Flexibel zelf kiezen wanneer uw kind meedoet met zwemles (€18,50 per les).',
    amount: '€200', per: 'per 10 lessen',
    features: ['Ideaal voor drukke ouders', 'Een halfjaar geldig', 'Niet overdraagbaar', EXCL],
  },
  turbo: {
    title: 'Turbo pakketten ABC', accent: 'var(--rasp)', download: true,
    description: '1x per week, 90 minuten per les.',
    amount: '€1050', per: 'A-diploma',
    alternatives: ['Pakket B-diploma: €450', 'Pakket C-diploma: €350'],
    features: ['Vanaf 5 jaar oud', 'Lesduur 90 min per les'],
  },
  peuter: {
    title: 'Peuterzwemmen', accent: 'var(--aqua)',
    description: `Inclusief periodieke ontwikkelrapportage. ${BLOK}`,
    amount: '€14', per: 'per les van 30 min',
    alternatives: ['€28 per les van 60 min'],
    features: ['Leeftijd vanaf 3,5 jaar', '10 zwemlessen per zwemblok', 'Betalen per blok', 'Lesduur 30 min', 'Kleine groepen', EXCL],
  },
  zwemvaardigheid: {
    title: 'Zwemvaardigheid 1, 2 en 3', accent: 'var(--navy)',
    description: BLOK, amount: '€23', per: 'per les van 60 min',
    features: ['Periodieke rapportage online', 'ABC-diploma is vereist', 'Lesduur 60 min', EXCL],
  },
  snorkelen: {
    title: 'Snorkelen 1, 2 en 3', accent: 'var(--aqua)',
    description: BLOK, amount: '€23', per: 'per les van 60 min',
    features: ['Periodieke rapportage online', 'ABC-diploma is vereist', 'Lesduur 60 min', EXCL],
  },
} satisfies Record<string, Price>;

/** Lesgeld turbo-pakketten zoals vermeld op de pagina Turbo zwemmen. */
export const TURBO_PAKKETTEN: { diploma: 'A' | 'B' | 'C'; price: string }[] = [
  { diploma: 'A', price: '€850' },
  { diploma: 'B', price: '€400' },
  { diploma: 'C', price: '€400' },
];

/* ---------------------------------------------------------------- rooster */
export const DAYS = ['Maandag', 'Zaterdag', 'Zondag'] as const;
export interface ScheduleRow { program: string; note?: string; times: [string | null, string | null, string | null] }
export const SEASON = '2026-2027';
export const SCHEDULE: ScheduleRow[] = [
  { program: 'Zwem-ABC beginners', note: 'Ondiep', times: ['15:00 – 18:00', '12:00 – 17:45', '14:30 – 18:00'] },
  { program: 'Zwem-ABC gevorderd', note: 'Diep', times: ['16:45 – 18:15', '15:45 – 17:45', '16:15 – 18:15'] },
  { program: 'Peuterzwemmen', times: ['15:00 – 18:00', '12:00 – 17:45', '14:30 – 18:00'] },
  { program: 'Snorkelen en zwemvaardigheid', note: '1, 2 & 3', times: [null, '16:45 – 17:45', '16:15 – 18:15'] },
];
export const LESVRIJ: string[] = ['21, 25, 26 en 27 december', '8, 28 en 29 maart', '15, 16 en 17 mei'];
export const BLOKKEN: { blok: number; maand: string }[] = [
  { blok: 1, maand: 'Augustus' }, { blok: 2, maand: 'November' }, { blok: 3, maand: 'Januari' }, { blok: 4, maand: 'April' },
];

/* ---------------------------------------------------------------- embeds (iframes zoals op de oude site) */
export const EMBEDS = {
  calendar: 'https://calendar.google.com/calendar/embed?height=600&wkst=2&ctz=Europe%2FAmsterdam&showPrint=0&showCalendars=0&mode=AGENDA&showTz=0&src=YWQ5MzliMzU4N2JiMDUzNzJiYmE3NWExYzQ0NzEwOTkyOTk3NWFkZjkzMzNlYTg4OGRiZDQ4YTA2ZDM3MDA3MUBncm91cC5jYWxlbmRhci5nb29nbGUuY29t&color=%23f6bf26',
  map: 'https://maps.google.com/maps?q=snelliuslaan%201%2C%20Badhoevedorp&t=m&z=15&output=embed&iwloc=near',
  wescoreToken: 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxNWM3OWQwYi04MmZmLTRkZjMtYWQ0YS01YmM3MTUxYjkzMzMiLCJleHAiOm51bGwsImp0aSI6IjE1Yzc5ZDBiLTgyZmYtNGRmMy1hZDRhLTViYzcxNTFiOTMzM29hYlk0YzZ6U0EifQ.qXJZwfglbfg40OBg3sLEb78g8P1hQCthaH1wSCgE7I0',
  wescoreId: 'we-score-form-297',
} as const;

/* ---------------------------------------------------------------- reviews (Google) */
export interface Review { name: string; color: string; text: string }
export const REVIEWS: Review[] = [
  { name: 'Rahiel', color: '#0A8BC4', text: 'Zwemschool The Talents is een echte aanrader. Binnen 1 jaar heeft mijn zoon zijn A, B en C diploma behaald. Ze zwemmen in kleine groepen zodat je kind voldoende aandacht krijgt en er wordt duidelijk gecommuniceerd richting de ouders en ze staan altijd klaar voor vragen. Kortom, een zeer tevreden ouder die het een ieder aanraad om zijn/haar kind hier onder te brengen.' },
  { name: 'J Elmo', color: '#D72E52', text: 'Een zeer goeie zwemschool. De zwemlessen zijn uitstekend, net als de zwemleraren die onze zoontje onder hun hoede hadden. Kleine groepjes en maatwerk. Mijn zoontje heeft zijn A, B en C diploma behaald. Ik raad iedereen aan om hier zijn kinderen aan te melden.' },
  { name: 'Havva Tuncer', color: '#004A8C', text: 'Een hele fijne en kindvriendelijke zwemschool met een betrokken, geduldig en deskundig zwemteam waarbij leren zwemmen ook spelenderwijs gebeurd. De juffen en de meesters zijn lief voor de kinderen. Onze dochter heeft haar A, B en C diploma gehaald. Op de dag van haar afzwemmen voor haar C zei onze dochter ‘Ik ga meester Ouahib missen’. We kijken terug op een mooie reis in het water met veel waterpret voor onze dochter. We hebben haar echt zien groeien tijdens haar reis in het water.' },
  { name: 'Mitchell Alvares', color: '#0E1660', text: 'Geweldige zwemschool! Goede en persoonlijke begeleiding van de kinderen. De kinderen zwommen eerst bij optisport in het sloterparkbad. Bij het sloterparkbad zagen we na maanden zwemlessen nauwelijks progressie. Na onderzoek terecht gekomen bij The Talents! Bij The talents wordt er les gegeven in kleine groepen en er is veel persoonlijke begeleiding. Mijn zoon had zijn A,B en C binnen no time. The talents is echt een aanrader voor alle ouders in Amsterdam en omgeving.' },
  { name: 'Ellae Atmani', color: '#0A8BC4', text: 'Afgelopen week heeft mijn zoontje zijn A-diploma behaald. Wij zijn super tevreden over de manier van lesgeven. Het zijn kleine groepjes en de leraren geven de kinderen persoonlijk aandacht. Eindelijk een zwemschool die kinderen niet als nummertje ziet, maar echt om ze geeft. Op naar het volgende diploma van mn jongste zoontje.' },
];

/* ---------------------------------------------------------------- FAQ */
export interface Faq { q: string; a: string; link?: { text: string; href: string; before: string; after: string } }
export const FAQ: Faq[] = [
  { q: 'Hoe kan ik mijn kind inschrijven?', a: 'U kunt uw kind inschrijven via het online inschrijfformulier op onze website.', link: { before: 'U kunt uw kind inschrijven via het ', text: 'online inschrijfformulier', href: ROUTES.inschrijven, after: ' op onze website.' } },
  { q: 'Wat zijn de kosten van de zwemlessen?', a: 'De tarieven voor onze zwemlessen vindt u op de pagina Tarieven op onze website.', link: { before: 'De tarieven voor onze zwemlessen vindt u op de pagina ', text: 'Tarieven', href: ROUTES.tarieven, after: ' op onze website.' } },
  { q: 'Hoe groot zijn de lesgroepen?', a: 'Wij werken met kleine groepen om persoonlijke aandacht te garanderen.' },
  { q: 'Wat is het niveau van de instructeurs?', a: 'Onze instructeurs zijn gediplomeerd en zeer ervaren.' },
  { q: 'Hoe lang duurt het om een diploma te behalen?', a: 'Dit varieert per kind, afhankelijk van het leertempo. We bieden maatwerk om elk kind optimaal te ondersteunen.' },
  { q: 'Zijn er wachtlijsten?', a: 'Wij hebben beperkte wachtlijsten, waardoor uw kind vrijwel direct kan starten.' },
];

/* ---------------------------------------------------------------- werkwijze */
export const STEPS: { title: string; text: string }[] = [
  { title: 'Inschrijving', text: 'Ouders schrijven hun kind in via het online inschrijfformulier op de website.' },
  { title: 'Intake en niveaubepaling', text: 'We starten met een intakegesprek en een eerste zwemles om het niveau van het kind te bepalen.' },
  { title: 'Lesrooster en groepsindeling', text: 'Op basis van het niveau wordt het kind ingedeeld in een geschikte lesgroep. We werken met kleine groepen voor optimale begeleiding.' },
  { title: 'Start zwemlessen', text: 'De zwemlessen beginnen volgens het afgesproken rooster. Elke les duurt ongeveer 45 minuten.' },
  { title: 'Voortgangscontrole', text: 'De voortgang van elk kind wordt regelmatig geëvalueerd. Bij voldoende vooruitgang kunnen ze doorstromen naar een hoger niveau.' },
  { title: 'Extra ondersteuning (indien nodig)', text: 'Als een kind extra hulp nodig heeft, bieden we maatwerklessen aan om aan specifieke behoeften te voldoen.' },
  { title: 'Diploma-uitreiking', text: 'Na het behalen van alle benodigde vaardigheden wordt het zwemdiploma uitgereikt tijdens een feestelijke ceremonie.' },
];
export const STEPS_SHORT: { title: string; text: string }[] = [
  { title: 'Inschrijven', text: 'U schrijft zich in via de website door op een van de knoppen ‘Inschrijven’ te klikken.' },
  { title: 'Kies uw pakket', text: 'Kies voor de strippenkaart met veel flexibiliteit of voor het voordelige abonnement.' },
  { title: 'Eerste zwemles', text: 'De eerste zwemles wordt in samenspraak met u ingepland.' },
];

/** Vijf USP-banen op de homepage. */
export const UNIEK: { title: string; text: string; anchor?: string }[] = [
  { title: 'Maatwerk', text: 'Elk kind leert op zijn eigen tempo en niveau.', anchor: 'maatwerk' },
  { title: 'Kleine groepen', text: 'Meer individuele aandacht en een persoonlijke benadering.', anchor: 'kleine-groep' },
  { title: 'Zeer ervaren docenten', text: 'Gediplomeerde instructeurs met jarenlange ervaring.' },
  { title: 'Gratis parkeren', text: 'Bij ons zwembad in Badhoevedorp parkeert u gratis.' },
  { title: 'Leerlingvolgsysteem', text: 'Volg de ontwikkeling van uw kind online.' },
];
