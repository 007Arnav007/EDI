// backend/phase3_webpage_generator/templates/ui_panel_template.jsx

export const UI_PANEL_TEMPLATE = `
export default function UIPanel() {
  return (
    <div className="space-y-3">
      <h2 className="text-xl font-bold">{PRODUCT_NAME}</h2>
      <p className="text-gray-600">Features: {FEATURES}</p>
    </div>
  );
}
`;
 
