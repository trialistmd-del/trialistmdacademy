import 'server-only';
import fs from 'node:fs';
import path from 'node:path';
import { Resend } from 'resend';

interface Mail { to: string; subject: string; text: string; html: string; attachments?: { filename: string; content: Buffer }[] }

const FROM = () => process.env.EMAIL_FROM || 'TrialistMD Academy <academy@trialistmd.com>';

async function send(mail: Mail) {
  const key = process.env.RESEND_API_KEY;
  if (key) {
    const resend = new Resend(key);
    const { error } = await resend.emails.send({
      from: FROM(), to: mail.to, subject: mail.subject, text: mail.text, html: mail.html,
      attachments: mail.attachments?.map(a => ({ filename: a.filename, content: a.content })),
    });
    if (error) throw new Error(`Email could not be sent: ${error.message}`);
    return;
  }
  if (process.env.NODE_ENV === 'production' && process.env.ALLOW_DEV_STORE !== '1') {
    throw new Error('RESEND_API_KEY is not set, so sign-in emails cannot be sent.');
  }
  // Development: write the message to .data/outbox and the console instead of sending it.
  const dir = path.join(process.cwd(), '.data', 'outbox');
  fs.mkdirSync(dir, { recursive: true });
  const file = path.join(dir, `${Date.now()}-${mail.to.replace(/[^a-z0-9]/gi, '_')}.json`);
  fs.writeFileSync(file, JSON.stringify({ ...mail, attachments: mail.attachments?.map(a => a.filename) }, null, 2));
  console.log(`\n[dev email] to ${mail.to}: ${mail.subject}\n${mail.text}\n`);
}

const shell = (body: string) => `<!doctype html><html><body style="margin:0;background:#FCE0D0;font-family:Arial,sans-serif;color:#493426">
<div style="max-width:520px;margin:24px auto;background:#FFF8F5;border-radius:20px;padding:28px">
<p style="font-family:Georgia,serif;font-size:22px;margin:0 0 16px">TrialistMD <span style="color:#B4531B">Academy</span></p>${body}
<p style="font-size:12px;margin-top:24px;opacity:.8">Educational content; not regulatory or clinical advice.</p></div></body></html>`;

export async function sendSignInEmail(to: string, code: string, link: string, minutes: number) {
  await send({
    to,
    subject: `Your TrialistMD Academy sign-in code: ${code}`,
    text: `Your sign-in code is ${code}. It expires in ${minutes} minutes.\n\nOr open this link to sign in:\n${link}\n\nIf you did not ask for this, you can ignore this email.`,
    html: shell(`<p>Your sign-in code is</p><p style="font-size:30px;letter-spacing:6px;font-weight:bold;margin:8px 0 16px">${code}</p>
<p>It expires in ${minutes} minutes. Or sign in with one click:</p>
<p><a href="${link}" style="display:inline-block;background:#E97832;color:#2B1C12;font-weight:bold;padding:12px 18px;border-radius:12px;text-decoration:none">Sign in to TrialistMD Academy</a></p>
<p style="font-size:13px">If you did not ask for this, you can ignore this email.</p>`),
  });
}

export async function sendCertificateEmail(to: string, name: string, certId: string, verifyUrl: string, pdf: Buffer) {
  await send({
    to,
    subject: 'Your TrialistMD Academy certificate',
    text: `Congratulations, ${name}. You have completed the course.\n\nCertificate ID: ${certId}\nVerify it at: ${verifyUrl}\n\nYour certificate is attached as a PDF.`,
    html: shell(`<p>Congratulations, ${name.replace(/</g, '&lt;')}. You have passed every module.</p>
<p>Certificate ID: <strong>${certId}</strong></p><p>Anyone can check it at <a href="${verifyUrl}">${verifyUrl}</a>.</p><p>Your certificate is attached as a PDF.</p>`),
    attachments: [{ filename: `TrialistMD-Academy-certificate-${certId}.pdf`, content: pdf }],
  });
}
