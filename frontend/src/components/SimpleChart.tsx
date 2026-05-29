type Point = { price: number; date?: string };
export function SimpleChart({ points }: { points: Point[] }) {
  const prices = points.map((point) => point.price);
  const min = Math.min(...prices);
  const max = Math.max(...prices);
  const coords = points.map((point, index) => {
    const x = (index / Math.max(points.length - 1, 1)) * 100;
    const y = 35 - ((point.price - min) / Math.max(max - min, 1)) * 30;
    return `${x},${y}`;
  }).join(" ");
  return <svg className="chart" viewBox="0 0 100 40" role="img"><polyline points={coords} fill="none" stroke="currentColor" strokeWidth="2" /></svg>;
}
