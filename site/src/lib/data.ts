// Build time only: reads the job's JSON from disk, so never import this from client code.
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import type { Meta, Pick, PicksFile, Prop, PropsFile, RecordFile } from '../types/contract';

export function loadData(dir = process.env.DATA_DIR ?? '../data'): {
  meta: Meta;
  picks: Pick[];
  props: Prop[];
  record: RecordFile;
} {
  const read = <T>(name: string): T => JSON.parse(readFileSync(join(dir, `${name}.json`), 'utf8')) as T;
  return {
    meta: read<Meta>('meta'),
    picks: read<PicksFile>('picks').picks,
    props: read<PropsFile>('props').props,
    record: read<RecordFile>('record'),
  };
}
