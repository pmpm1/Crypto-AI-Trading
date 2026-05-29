import { useEffect, useRef } from 'react';
import { createChart, LineSeries } from 'lightweight-charts';

export function PriceChart({ prices }: { prices: number[] }) {
  const ref = useRef<HTMLDivElement | null>(null);
  useEffect(() => {
    if (!ref.current) return;
    const chart = createChart(ref.current, { height: 140, layout: { background: { color: '#111827' }, textColor: '#d1d5db' }, grid: { vertLines: { color: '#1f2937' }, horzLines: { color: '#1f2937' } } });
    const series = chart.addSeries(LineSeries, { color: '#38bdf8', lineWidth: 2 });
    series.setData(prices.map((value, index) => ({ time: (index + 1) as never, value })));
    chart.timeScale().fitContent();
    return () => chart.remove();
  }, [prices]);
  return <div ref={ref} className="chart" />;
}
