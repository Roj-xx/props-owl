// Build time only: reads the job's JSON from disk, so never import this from client code.
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import type { Meta, Pick, PicksFile, Prop, PropsFile, RecordFile } from '../types/contract';

export function loadData(dir = process.env.DATA_DIR ?? '../data'): {
  meta: Meta;
  picks: Pick[];
  props: Prop[];
  propsOfDay: string[];
  record: RecordFile;
} {
  const read = <T>(name: string): T => JSON.parse(readFileSync(join(dir, `${name}.json`), 'utf8')) as T;
  const props = read<PropsFile>('props');
  return {
    meta: read<Meta>('meta'),
    picks: read<PicksFile>('picks').picks,
    props: props.props,
    propsOfDay: props.props_of_day,
    record: read<RecordFile>('record'),
  };
}
