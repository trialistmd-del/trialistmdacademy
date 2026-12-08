import 'server-only';
import fs from 'node:fs';
import path from 'node:path';
import { PDFDocument, StandardFonts, rgb, type PDFFont } from 'pdf-lib';
import fontkit from '@pdf-lib/fontkit';
import type { Certificate } from './store';
import { siteUrl } from './auth';

const hex = (h: string) => rgb(parseInt(h.slice(1, 3), 16) / 255, parseInt(h.slice(3, 5), 16) / 255, parseInt(h.slice(5, 7), 16) / 255);
const C = { peach: hex('#FCE0D0'), ivory: hex('#FFF8F5'), orange: hex('#E97832'), choc: hex('#493426'), teal: hex('#286D70'), lav: hex('#7760D8'), gold: hex('#F3D17C'), sage: hex('#A8D6B9') };

export function formatDate(iso: string) {
  return new Date(iso).toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: process.env.APP_TIMEZONE || 'Asia/Kolkata' });
}

/** A4 landscape certificate. Standard PDF fonts only, so no font files need to be bundled. */
export async function renderCertificatePdf(cert: Certificate): Promise<Uint8Array> {
  const pdf = await PDFDocument.create();
  pdf.setTitle(`TrialistMD Academy certificate ${cert.id}`);
  pdf.setAuthor('TrialistMD Academy');
  pdf.setSubject(cert.courseTitle);
  const page = pdf.addPage([841.89, 595.28]);
  const { width: W, height: H } = page.getSize();
  const serif = await pdf.embedFont(StandardFonts.TimesRoman);
  const serifB = await pdf.embedFont(StandardFonts.TimesRomanBold);
  // The learner's name may contain characters outside the standard PDF fonts (e.g. accents, Greek, Cyrillic): use an embedded Unicode font.
  pdf.registerFontkit(fontkit);
  const nameFont = await pdf.embedFont(fs.readFileSync(path.join(process.cwd(), 'assets', 'fonts', 'DejaVuSerif-Bold.ttf')), { subset: true });
  const sans = await pdf.embedFont(StandardFonts.Helvetica);
  const sansB = await pdf.embedFont(StandardFonts.HelveticaBold);

  page.drawRectangle({ x: 0, y: 0, width: W, height: H, color: C.peach });
  page.drawRectangle({ x: 28, y: 28, width: W - 56, height: H - 56, color: C.ivory, borderColor: C.orange, borderWidth: 2 });
  // accent bars
  const bars = [C.lav, C.sage, C.gold, C.teal];
  bars.forEach((c, i) => page.drawRectangle({ x: 28 + i * ((W - 56) / 4), y: H - 40, width: (W - 56) / 4, height: 12, color: c }));

  const center = (text: string, y: number, font: PDFFont, size: number, color = C.choc) => {
    const w = font.widthOfTextAtSize(text, size);
    page.drawText(text, { x: (W - w) / 2, y, size, font, color });
  };
  const fit = (text: string, font: PDFFont, max: number, start: number) => { let s = start; while (s > 14 && font.widthOfTextAtSize(text, s) > max) s -= 1; return s; };

  center('TrialistMD Academy', H - 100, serifB, 26);
  center('CERTIFICATE OF COMPLETION', H - 140, sansB, 12, C.teal);
  center('This certifies that', H - 200, sans, 13);
  center(cert.learnerName, H - 250, nameFont, fit(cert.learnerName, nameFont, W - 200, 36));
  page.drawLine({ start: { x: W / 2 - 200, y: H - 262 }, end: { x: W / 2 + 200, y: H - 262 }, thickness: 1, color: C.orange });
  center('has passed every module and assessment of', H - 300, sans, 13);
  center(cert.courseTitle, H - 336, serifB, fit(cert.courseTitle, serifB, W - 200, 24));
  center(`Completed on ${formatDate(cert.issuedAt)}`, H - 380, sans, 12);

  page.drawText(`Certificate ID: ${cert.id}`, { x: 64, y: 78, size: 11, font: sansB, color: C.choc });
  page.drawText(`Verify at ${siteUrl()}/verify`, { x: 64, y: 62, size: 10, font: sans, color: C.choc });
  const disclaimer = 'Educational content; not regulatory or clinical advice.';
  page.drawText(disclaimer, { x: W - 64 - sans.widthOfTextAtSize(disclaimer, 9), y: 62, size: 9, font: sans, color: C.choc });
  return pdf.save();
}
