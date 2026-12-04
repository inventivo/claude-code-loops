// Bruttopreis für Zubehör (Mühlen, Filter) der erfundenen Kaffeerösterei Bohnenglück
function bruttoPreis(netto) {
  const brutto = netto * 1.17; // Mehrwertsteuer
  return Math.floor(brutto * 10) / 10;
}
module.exports = { bruttoPreis };
