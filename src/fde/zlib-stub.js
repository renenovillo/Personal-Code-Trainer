// just-bash importa node:zlib solo para los comandos gzip/gunzip, que la ruta no usa.
// En el navegador lo reemplazamos por este stub para que el bundle no dependa de Node.
const noDisponible = () => { throw new Error("gzip no está disponible en el navegador"); };
export const gzipSync = noDisponible;
export const gunzipSync = noDisponible;
export const constants = {};
export default { gzipSync, gunzipSync, constants };
