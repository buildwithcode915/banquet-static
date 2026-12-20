import type { NextConfig } from 'next';

const nextConfig: NextConfig = {
  output: 'standalone',
  poweredByHeader: false,
  trailingSlash: true,
  images: { unoptimized: true },
  turbopack: { root: process.cwd() }
};

export default nextConfig;
