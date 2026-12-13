import { formatPHT } from './format';
import { t, type Lang } from './i18n';

type Item = { sport: string; starts_at: string };
type Data = { picks: Item[]; props: Item[]; generatedAt: string };

// Football has no current results source; drop this once it does.
export const hasNoFootball = ({ picks, props }: Data) => ![...picks, ...props].some((x) => x.sport === 'football');

// The contract has no schedule, so "next game" is the earliest upcoming start the data mentions.
export function emptyText(lang: Lang, sport: string, data: Data): string {
  if (sport === 'football' && hasNoFootball(data)) return t(lang, 'empty.football');
  const next = [...data.picks, ...data.props]
    .filter((x) => (sport === 'all' || x.sport === sport) && Date.parse(x.starts_at) > Date.parse(data.generatedAt))
    .map((x) => x.starts_at)
    .sort((a, b) => Date.parse(a) - Date.parse(b))[0];
  const none = t(lang, 'empty.games');
  return next ? `${none} ${t(lang, 'empty.next', { time: formatPHT(next, lang, 'datetime') })}` : none;
}
