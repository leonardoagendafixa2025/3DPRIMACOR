/* Leitor de DWG: LibreDWG (GPL-3.0) via @mlightcad/libredwg-web 0.9.4 */
import { LibreDwg, createModule } from '@mlightcad/libredwg-web';
window.LeitorDWG = async function (wasmBinary, bytes) {
  const mod = await createModule({ wasmBinary });
  const lib = LibreDwg.createByWasmInstance(mod);
  const dwg = lib.dwg_read_data(bytes, 0);
  if (dwg == null) throw new Error('dwg');
  const db = lib.convert(dwg);
  lib.dwg_free(dwg);
  return db;
};
