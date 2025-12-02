// backend/phase3_webpage_generator/templates/next_page_template.js
export const NEXT_PAGE_TEMPLATE = `
import dynamic from 'next/dynamic';
import Head from 'next/head';
import Viewer from '../components/generated/Viewer_{PAGE_ID}';
import UIPanel from '../components/generated/UIPanel_{PAGE_ID}';
import EnvSelector from '../components/generated/EnvSelector_{PAGE_ID}';

export default function ProductPage() {
  return (
    <>
      <Head>
        <title>{PRODUCT_TITLE} | AR/VR Experience</title>
      </Head>

      <main className="h-screen w-screen flex flex-row bg-gray-100">
        <div className="flex-grow">
          <Viewer />
        </div>
        <div className="w-[350px] bg-white shadow-xl p-4">
          <UIPanel />
          <EnvSelector />
        </div>
      </main>
    </>
  );
}
`;
 
