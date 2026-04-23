"use client"

import React from 'react'
import { 
  LineChart, 
  Line, 
  XAxis, 
  YAxis, 
  CartesianGrid, 
  Tooltip, 
  ResponsiveContainer, 
  Area,
  AreaChart
} from 'recharts'

// Production-grade Type Definitions
export interface SalesDataPoint {
  name: string
  actual: number
  projected: number
}

interface SalesChartProps {
  data: SalesDataPoint[]
}

export function SalesChart({ data }: SalesChartProps) {
  // Empty State Handler
  if (!data || data.length === 0) {
    return (
      <div className="h-[350px] w-full flex flex-col items-center justify-center border-2 border-dashed border-slate-200 rounded-xl bg-slate-50/50">
        <p className="text-slate-400 text-sm font-medium">No sales data available for this period.</p>
      </div>
    )
  }

  return (
    <div className="h-[350px] w-full mt-4">
      <ResponsiveContainer width="100%" height="100%">
        <LineChart 
          data={data} 
          margin={{ top: 5, right: 5, left: -20, bottom: 0 }}
        >
          {/* Subtle Grid - Horizontal only for a cleaner look */}
          <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#f1f5f9" />
          
          <XAxis 
            dataKey="name" 
            axisLine={false} 
            tickLine={false} 
            tick={{ fill: '#94a3b8', fontSize: 12 }}
            dy={10}
          />
          
          <YAxis 
            axisLine={false} 
            tickLine={false} 
            tick={{ fill: '#94a3b8', fontSize: 12 }}
            tickFormatter={(value) => `$${value >= 1000 ? `${value/1000}k` : value}`}
          />
          
          {/* Custom Tooltip with Nova Styling */}
          <Tooltip 
            contentStyle={{ 
              backgroundColor: '#ffffff',
              borderRadius: '12px', 
              border: '1px solid #e2e8f0',
              boxShadow: '0 10px 15px -3px rgba(0,0,0,0.1)',
              padding: '12px'
            }}
            itemStyle={{ fontSize: '12px', fontWeight: 600 }}
            labelStyle={{ fontSize: '12px', color: '#64748b', marginBottom: '4px' }}
          />
          
          {/* Aura Projection (Dashed Line) */}
          <Line 
            type="monotone" 
            dataKey="projected" 
            stroke="#94a3b8" 
            strokeWidth={2} 
            strokeDasharray="5 5" 
            dot={false} 
            activeDot={false}
            name="Aura Projection"
          />

          {/* Actual Sales (Bold Solid Line) */}
          <Line 
            type="monotone" 
            dataKey="actual" 
            stroke="#2563eb" 
            strokeWidth={3} 
            dot={{ r: 4, fill: '#2563eb', strokeWidth: 2, stroke: '#fff' }} 
            activeDot={{ r: 6, strokeWidth: 0 }} 
            name="Actual Sales"
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  )
}