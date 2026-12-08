/** @type {import('next').NextConfig} */
const nextConfig = {
  // Content files are read at request time from /content; include them in serverless bundles.
  outputFileTracingIncludes: { '/**': ['./content/**/*', './assets/fonts/**/*'] },
  poweredByHeader: false,
};
export default nextConfig;
