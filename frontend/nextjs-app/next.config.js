/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  webpack: (config, { isServer }) => {
    // allow importing backend/core client modules if you copy them into components/
    if (!isServer) {
      config.resolve.fallback = { fs: false, path: false };
    }
    return config;
  }
};

module.exports = nextConfig;
 
