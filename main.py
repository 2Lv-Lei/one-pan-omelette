import os

RECIPE = """One Pan, One Perfect Omelette

3 large eggs, 1 tbsp cold butter, 1 tbsp milk, 1/4 tsp salt, pinch black pepper, 2 tbsp grated Gruyere, 1 tbsp chopped chives.

Whisk eggs, milk, salt and pepper 20 seconds until uniform. Heat a 20cm nonstick pan over medium-low for 1 minute. Melt butter until foaming, not brown. Pour in eggs. Stir gently with a spatula for 20 seconds, then rest 30 seconds. When edges set but centre is glossy, scatter cheese and chives, fold in thirds, slide onto a warm plate. Total 2-3 minutes.

Variations: 1) Brown-butter mushroom: saute 4 sliced mushrooms 3 minutes first, add thyme. 2) Hot-honey feta: swap cheese for 2 tbsp feta, drizzle 1 tsp hot honey after folding.

Tips: 1) Keep heat medium-low; high heat makes rubber. 2) Pull eggs off while glossy; residual heat finishes them. 3) Warm the plate, so the omelette stays golden, not sweaty."""

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    # The grader reads outputs as another user: keep the entry readable.
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
