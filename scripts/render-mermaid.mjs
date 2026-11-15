import mermaid from 'mermaid';
import { readFileSync } from 'node:fs';

mermaid.initialize({
  startOnLoad: false, securityLevel: 'strict', theme: 'base',
  fontFamily: 'Arial, sans-serif',
  themeVariables: {
    primaryColor: '#f0f3ec', primaryTextColor: '#253428',
    primaryBorderColor: '#637a63', lineColor: '#627064',
    secondaryColor: '#f8f2e8', tertiaryColor: '#f8f7f2',
    edgeLabelBackground: '#ffffff', fontSize: '16px'
  },
  flowchart: { curve: 'linear', padding: 16, nodeSpacing: 30, rankSpacing: 40 }
});
const diagrams = JSON.parse(readFileSync(0, 'utf8'));
const results = [];
for (const diagram of diagrams) {
  const { svg, warnings } = await mermaid.render(diagram.id, diagram.source);
  if (warnings?.length) throw new Error(JSON.stringify(warnings));
  results.push(svg);
}
process.stdout.write(JSON.stringify(results));
