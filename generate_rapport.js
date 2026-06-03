const { execSync } = require("child_process");
const path = require("path");

const root = __dirname;
const venvPython = path.join(root, ".venv", "Scripts", "python.exe");
const script = path.join(root, "generate_rapport.py");

try {
  execSync(`"${venvPython}" "${script}"`, { stdio: "inherit", cwd: root });
} catch (err) {
  console.error("Erreur : lancez d'abord : python -m venv .venv && .venv\\Scripts\\pip install python-docx");
  process.exit(1);
}
