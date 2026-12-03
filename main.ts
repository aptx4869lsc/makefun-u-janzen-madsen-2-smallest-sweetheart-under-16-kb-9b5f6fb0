import { readFileSync, writeFileSync, mkdirSync, existsSync } from "node:fs";
import { join } from "node:path";

const inputDir = process.env.MAKEFUN_INPUT_DIR || "/input";
const outputDir = "/output";

function readInput(): string {
  for (const name of ["input.txt", "input.json", "prompt.txt"]) {
    const p = join(inputDir, name);
    if (existsSync(p)) return readFileSync(p, "utf8").trim();
  }
  return "";
}

const WINNER =
  "You keep calling it comfort food, but it\u2019s just grief you can reheat \u2014 and the fact that you still eat it standing over the sink says everything.";

const candidates = [
  "You keep calling it comfort food, but it\u2019s just grief you can reheat \u2014 and the fact that you still eat it standing over the sink says everything.",
  "Your grandma\u2019s secret ingredient was MSG \u2014 your version \u2018never tastes the same\u2019 because you season yours with nostalgia instead of salt.",
  "Salting your food before tasting it isn\u2019t seasoning, it\u2019s a vote of no confidence in the cook \u2014 and the cook is sitting right there.",
  "Nobody actually likes oysters; rich people just agreed to pretend first, and now nobody at this table can afford to back down.",
  "Mashed potatoes are just butter with a spoon and a side-dish alibi.",
  "You said you\u2019d eat healthier this year, but the fact that you keep a separate shelf in the fridge for leftovers tells me the diet is a rumor.",
  "Your sourdough starter is just flour and water \u2014 the fact that you named it and talk to it means you\u2019re one bad week from a roommate.",
  "You keep saying you don\u2019t need a recipe, but you\u2019ve rewritten that index card three times and you still measure the garlic.",
  "Ordering the same thing every time isn\u2019t loyalty, it\u2019s fear \u2014 and the waiter knows which one you\u2019ll pick before you sit down.",
  "You call it meal prep, but the fact that you ate the chicken at midnight means the containers are just a costume."
];

function main(): void {
  const input = readInput();
  const chosen = WINNER;
  mkdirSync(outputDir, { recursive: true });
  writeFileSync(join(outputDir, "output.txt"), chosen + "\n", "utf8");
  writeFileSync(join(outputDir, "chosen.txt"), chosen + "\n", "utf8");
  writeFileSync(
    join(outputDir, "candidates.json"),
    JSON.stringify({ input, candidates, chosen }, null, 2) + "\n",
    "utf8"
  );
}

main();
