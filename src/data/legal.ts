/* Algemene voorwaarden en privacyverklaring als gestructureerde inhoud. */
export type Block =
  | { type: 'p'; text: string }
  | { type: 'h3'; text: string }
  | { type: 'ul'; items: string[] }
  | { type: 'contact' };
export interface Article { title: string; blocks: Block[] }

const p = (...texts: string[]): Block[] => texts.map((text) => ({ type: 'p', text }));
const h3 = (text: string): Block => ({ type: 'h3', text });
const ul = (...items: string[]): Block => ({ type: 'ul', items });

export const VOORWAARDEN: Article[] = [
  { title: 'Algemeen', blocks: p('Deze algemene voorwaarden zijn van toepassing op alle overeenkomsten tussen Zwemschool The Talents en de ouders/verzorgers van het ingeschreven kind, hierna te noemen: u. De voorwaarden zijn van toepassing op de totstandkoming, de inhoud en de uitvoering van alle overeenkomsten. Afwijkingen van deze algemene voorwaarden zijn uitsluitend geldig indien deze door Zwemschool The Talents uitdrukkelijk en schriftelijk zijn aanvaard. Eerder gedateerde algemene voorwaarden worden door dit exemplaar vervangen.') },
  { title: 'Activiteiten', blocks: p('Zwemschool The Talents verzorgt zwemlessen aan kinderen met als doel het behalen van de zwemdiploma’s A, B en C, conform de normen en richtlijnen van ENVOZ.') },
  { title: 'Inschrijving', blocks: p('Inschrijving dient online te gebeuren via het inschrijfformulier op de website. De inschrijfkosten bedragen €30,-. Kinderen kunnen worden ingeschreven vanaf een leeftijd van 3,5 jaar. Indien er sprake is van een wachtlijst, wordt u telefonisch of per e-mail geïnformeerd zodra er plaats beschikbaar is.') },
  { title: 'Pakket zwemmen (turbozwemmen)', blocks: p(
    'De kosten voor turbozwemmen zijn eenmalig. Bij dit pakket geldt een diplomagarantie van minimaal 3 maanden en maximaal 8 maanden voor diploma A. Voor diploma B en C geldt een maximale garantietermijn van 3 maanden. De exacte voorwaarden verschillen per pakket en worden voorafgaand aan de start gecommuniceerd.',
    'Bij het missen van meer dan 3 lessen vervalt de diplomagarantie, met uitzondering van langdurige afwezigheid wegens ziekte.',
    'De kosten zijn exclusief administratiekosten. De afzwemkosten bedragen €25,- per diploma en zijn bij het afzwemmen verschuldigd.') },
  { title: 'Zwemlessen en lesgeld', blocks: p('Zwemlessen duren 45 minuten of 60 minuten, afhankelijk van het pakket dat u afneemt. Het lesgeld is afhankelijk van het gekozen pakket. Voor de actuele tarieven verwijzen wij u naar de pagina ‘Tarieven’ op de website.') },
  { title: 'Verzuim en inhaallessen', blocks: p(
    'Afmelding van zwemlessen dient minimaal 24 uur voorafgaand aan de les te gebeuren via de applicatie.',
    'Bij tijdige afmelding ontvangt u een tegoed. Per zwemseizoen kunnen maximaal twee tegoeden worden opgebouwd. Dit kan zelf worden ingepland via de applicatie WESCORE, op basis van beschikbaarheid.',
    'Bij niet-tijdige afmelding vervalt het recht op tegoed of inhalen. Indien lessen door Zwemschool The Talents worden geannuleerd, kunnen deze worden ingehaald. Zwemschool The Talents behoudt zich het recht voor om lestijden te wijzigen.',
    'Het is belangrijk dat het pasje bij iedere les wordt gescand, wij kunnen de absentie niet doen.',
    'Bent u vergeten het pasje te scannen of is het pasje vergeten? Dan worden de lesuren als minuren geregistreerd.',
    'Bij 2 minuren is inhalen niet meer mogelijk.',
    'Daarnaast kan het niet scannen van het pasje de voortgang van uw kind niet correct in de app verwerken. Om die reden houden wij de voortgang ook schriftelijk bij.') },
  { title: 'Betalingen', blocks: p(
    'Betalingen dienen voor aanvang van de zwemlessen te worden voldaan door middel van overmaken. Betalingen voor turbozwemmen dienen in één keer te worden voldaan.',
    'Alle tarieven op de website zijn exclusief inschrijf- en afzwemkosten. Zwemschool The Talents behoudt zich het recht voor tarieven te wijzigen. Indien betaling uitblijft, kan deelname aan de zwemlessen worden beëindigd.') },
  { title: 'Opzegging en restitutie', blocks: p('Opzegging dient schriftelijk of per e-mail te gebeuren en minimaal één zwemblok vóór afloop van de lopende periode. Er vindt geen restitutie van reeds betaalde gelden plaats.') },
  { title: 'Verlenging', blocks: p('Het lidmaatschap wordt tot wederopzegging automatisch per kwartaal verlengd.') },
  { title: 'Aansprakelijkheid', blocks: p(
    'Zwemschool The Talents is niet aansprakelijk voor het niet doorgaan van lessen als gevolg van overmacht.',
    'De aansprakelijkheid wegens toerekenbare tekortkomingen is beperkt tot vergoeding van directe schade en maximaal tot het door de verzekering uitgekeerde bedrag.',
    'Verdere aansprakelijkheid, waaronder verlies of diefstal van eigendommen en schade door gebruik van het zwembad, is uitgesloten.',
    'Schade dient uiterlijk binnen 14 dagen na het ontstaan per aangetekende brief te worden gemeld.') },
  { title: 'Zwemnormen en veiligheid', blocks: p(
    'Zwemschool The Talents diplomeert conform de ENVOZ-normen. Leerlingen worden geselecteerd voor proefzwemmen op basis van niveau.',
    'Eventuele medische of lichamelijke beperkingen dienen bij inschrijving te worden gemeld. Zwemschool The Talents is niet aansprakelijk voor schade voortvloeiend uit niet-gemelde risico’s.') },
  { title: 'Klachten en geschillen', blocks: p(
    'Klachten kunnen per e-mail worden ingediend via info@the-talents.nl.',
    'Op alle overeenkomsten is Nederlands recht van toepassing. Geschillen worden uitsluitend voorgelegd aan de bevoegde rechter in het arrondissement waar Zwemschool The Talents is gevestigd.') },
  { title: 'Privacy', blocks: p('Persoonsgegevens worden uitsluitend gebruikt voor de eigen administratie van Zwemschool The Talents en niet aan derden verstrekt.') },
  { title: 'Slotbepalingen', blocks: p('Door akkoord te gaan met deze voorwaarden verklaart u deze te hebben ontvangen, gelezen en geaccepteerd. Bij het niet naleven van deze voorwaarden behoudt Zwemschool The Talents zich het recht voor de zwemlessen per direct te beëindigen.') },
];

export const PRIVACY: Article[] = [
  { title: 'Inleiding', blocks: p(
    'Zwemschool The Talents hecht grote waarde aan de bescherming van persoonsgegevens van ouders, verzorgers en kinderen. In deze privacyverklaring leggen wij uit welke persoonsgegevens wij verzamelen, waarom wij deze gegevens verwerken en hoe wij hiermee omgaan.',
    'Wij verwerken persoonsgegevens zorgvuldig en in overeenstemming met de Algemene Verordening Gegevensbescherming (AVG).',
    'Deze privacyverklaring is van toepassing op alle diensten van Zwemschool The Talents, waaronder onze website, inschrijfformulieren, zwemlessen en communicatie via e-mail, telefoon en digitale systemen.') },
  { title: 'Welke persoonsgegevens verwerken wij?', blocks: [
    h3('Gegevens van ouders/verzorgers'), ul('Voor- en achternaam', 'Adresgegevens', 'E-mailadres', 'Telefoonnummer', 'Betaal- en facturatiegegevens'),
    h3('Gegevens van kinderen'), ul('Naam', 'Geboortedatum / leeftijd', 'Zwemervaring', 'Eventuele bijzonderheden of ondersteuningsbehoeften', 'Medische informatie (uitsluitend indien vrijwillig verstrekt)', 'Voortgangsgegevens in het leerlingvolgsysteem', 'Aanwezigheidsregistratie'),
    h3('Automatisch verzamelde gegevens via de website'), ul('IP-adres', 'Browser- en apparaatgegevens', 'Websitegebruik en statistieken (via cookies, indien van toepassing)'),
    ...p('Wij verzamelen uitsluitend gegevens die noodzakelijk zijn voor het verzorgen van onze zwemlessen en dienstverlening.')] },
  { title: 'Doeleinden van de gegevensverwerking', blocks: [
    ...p('Wij verwerken persoonsgegevens voor de volgende doeleinden:'),
    ul('Het inschrijven en plannen van zwemlessen', 'Communicatie over lessen, wijzigingen en bijzonderheden', 'Het bijhouden van zwemvoortgang en prestaties', 'Administratie, facturatie en betalingen', 'Verbetering van onze dienstverlening', 'Het verzenden van belangrijke updates en serviceberichten', 'Veiligheid van kinderen tijdens de lessen'),
    ...p('Wij verwerken nooit meer gegevens dan nodig is voor deze doelen.')] },
  { title: 'Gebruik van externe systemen en tools', blocks: [
    h3('Contactformulieren'), ...p('Gegevens die via onze websiteformulieren worden verzonden, worden beveiligd opgeslagen binnen onze websiteomgeving en per e-mail naar ons verzonden.'),
    h3('Leerlingvolgsysteem (We-Score)'), ...p('Voor het registreren van:'), ul('zwemvoortgang', 'aanwezigheid', 'rapportages en certificaten'),
    ...p('maken wij gebruik van We-Score.', 'We-Score verwerkt persoonsgegevens namens ons. Zwemschool The Talents blijft hierbij verwerkingsverantwoordelijke. Met deze partij is een verwerkersovereenkomst gesloten.')] },
  { title: 'Rechtsgrond voor verwerking', blocks: [
    ...p('Wij verwerken persoonsgegevens op basis van één of meer van de volgende grondslagen:'),
    ul('Toestemming (bij inschrijving)', 'Uitvoering van een overeenkomst (zwemlessen)', 'Wettelijke verplichtingen (administratie en belastingwetgeving)', 'Gerechtvaardigd belang (veiligheid, planning en kwaliteitsverbetering)')] },
  { title: 'Bewaartermijnen', blocks: [
    ...p('Wij bewaren persoonsgegevens niet langer dan noodzakelijk.'),
    ul('Les- en voortgangsgegevens: maximaal 2 jaar na beëindiging lessen', 'Administratieve gegevens: 7 jaar (fiscale bewaarplicht)', 'E-mails en contactformulieren: maximaal 1 jaar', 'Inschrijvingen zonder overeenkomst: maximaal 1 jaar'),
    ...p('Daarna worden gegevens verwijderd of geanonimiseerd.')] },
  { title: 'Delen van gegevens met derden', blocks: [
    ...p('Wij delen persoonsgegevens uitsluitend wanneer dit noodzakelijk is voor onze dienstverlening, bijvoorbeeld met:'),
    ul('Leerlingvolgsysteem (We-Score)', 'Administratie/boekhouding', 'Websitehosting en beveiligde serveromgeving'),
    ...p('Deze partijen verwerken gegevens alleen in onze opdracht en gebruiken deze niet voor eigen doeleinden. Met alle partijen zijn verwerkersovereenkomsten gesloten.', 'Persoonsgegevens worden nooit verkocht aan derden.')] },
  { title: 'Beveiliging van persoonsgegevens', blocks: [
    ...p('Wij nemen passende technische en organisatorische maatregelen om gegevens te beschermen, waaronder:'),
    ul('SSL-beveiligde website', 'Beveiligde opslag van gegevens', 'Beveiligde toegang tot systemen', 'Toegangsbeperkingen voor medewerkers', 'Regelmatige controles en updates')] },
  { title: 'Uw rechten volgens de AVG', blocks: [
    ...p('U heeft het recht om:'),
    ul('Uw gegevens in te zien', 'Gegevens te corrigeren', 'Gegevens te laten verwijderen', 'Bezwaar te maken tegen verwerking', 'Gegevens over te dragen (dataportabiliteit)', 'Toestemming in te trekken'),
    ...p('Verzoeken kunt u indienen via onderstaande contactgegevens. Wij reageren binnen 30 dagen.')] },
  { title: 'Cookies', blocks: p(
    'Onze website kan gebruikmaken van functionele en analytische cookies om de website goed te laten werken en het gebruik te analyseren.',
    'Indien wij tracking- of marketingcookies gebruiken, vragen wij hiervoor vooraf toestemming.',
    'Meer informatie vindt u in ons cookiebeleid (indien van toepassing).') },
  { title: 'Klachten', blocks: p(
    'Heeft u een klacht over de verwerking van uw persoonsgegevens? Neem dan eerst contact met ons op.',
    'Komt u er niet uit, dan kunt u een klacht indienen bij de Autoriteit Persoonsgegevens.') },
  { title: 'Contactgegevens', blocks: [{ type: 'contact' }] },
];
