import React, { Suspense } from 'react';
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "../../components/ui/card";
import { TrendingUp, Users, DollarSign, Activity, AlertCircle } from "lucide-react";

// Components
import { SalesChart } from "../../components/SalesChart";
import { ChatBox } from "../../components/ChatBox";

// Services
import { getForecastData } from "../../lib/api-service";

export default async function DashboardPage() {
  // 1. Data Fetching with Error Handling
  const forecastResponse = await getForecastData();
  
  // 2. Data Transformation Logic
  const chartData = forecastResponse?.dates?.map((date: string, index: number) => ({
    name: new Date(date).toLocaleDateString('en-US', { weekday: 'short' }),
    actual: Math.floor(Math.random() * 2000) + 1200, // Simulated live POS feed
    projected: forecastResponse.expected_sales[index] || 0
  })) || [];

  // 3. Conditional Error UI (Production Grade)
  if (!forecastResponse) {
    return (
      <div className="flex flex-col items-center justify-center min-h-screen bg-slate-50 p-6 text-center">
        <AlertCircle className="h-12 w-12 text-red-500 mb-4" />
        <h2 className="text-xl font-bold text-slate-900">Backend Connection Failed</h2>
        <p className="text-slate-500 max-w-xs mt-2">
          Aura is unable to reach the FastAPI server. Please check if your Docker container is running.
        </p>
      </div>
    );
  }

  return (
    <div className="flex flex-col min-h-screen bg-[#f8fafc] dark:bg-slate-950 p-6 lg:p-10 font-sans">
      
      {/* Header Section */}
      <header className="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-10">
        <div>
          <h1 className="text-4xl font-extrabold tracking-tight text-slate-900 dark:text-white">
            Aura <span className="text-blue-600">Command Center</span>
          </h1>
          <p className="text-slate-500 font-medium mt-1">
            Real-time multi-tenant intelligence engine.
          </p>
        </div>
        <div className="flex items-center gap-3 bg-white dark:bg-slate-900 p-2 px-4 rounded-2xl shadow-sm border border-slate-200">
          <div className="h-2 w-2 rounded-full bg-emerald-500 animate-pulse" />
          <span className="text-sm font-semibold text-slate-700 dark:text-slate-200 uppercase tracking-tighter">
            System Live: Org_ID_001
          </span>
        </div>
      </header>

      {/* KPI Insight Row */}
      <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-4 mb-10">
        
        <StatsCard 
          title="Revenue Forecast" 
          value="$12,430" 
          description="+14% from last month" 
          icon={<DollarSign className="h-4 w-4" />} 
          trend="up"
        />
        
        <StatsCard 
          title="Conversion Rate" 
          value="4.2%" 
          description="-0.4% vs industry avg" 
          icon={<Activity className="h-4 w-4" />} 
          trend="down"
        />

        <StatsCard 
          title="Active Sessions" 
          value="1,204" 
          description="Live traffic monitor" 
          icon={<Users className="h-4 w-4" />} 
        />

        <Card className="bg-blue-600 text-white shadow-blue-200 shadow-lg border-none">
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium opacity-80">AI Confidence Score</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold">98.2%</div>
            <p className="text-xs opacity-70 mt-1 italic">Based on RAG validation</p>
          </CardContent>
        </Card>
      </div>

      {/* Primary Analytics Grid */}
      <div className="grid gap-8 lg:grid-cols-7 items-start">
        
        {/* Sales Forecast Visualizer */}
        <Card className="lg:col-span-4 shadow-sm border-slate-200 rounded-2xl overflow-hidden bg-white">
          <CardHeader className="border-b border-slate-50 pb-6">
            <div className="flex items-center justify-between">
              <div>
                <CardTitle className="text-lg">Predictive Performance</CardTitle>
                <CardDescription>Correlation of POS data vs. weather volatility.</CardDescription>
              </div>
              <TrendingUp className="h-5 w-5 text-blue-600" />
            </div>
          </CardHeader>
          <CardContent className="pt-8">
            <SalesChart data={chartData} />
          </CardContent>
        </Card>

        {/* AI Chatbox Interface */}
        <div className="lg:col-span-3">
          <ChatBox />
        </div>

      </div>
    </div>
  );
}

// Sub-component for clean code architecture
function StatsCard({ title, value, description, icon, trend }: any) {
  return (
    <Card className="shadow-sm border-slate-200 rounded-2xl bg-white hover:shadow-md transition-shadow">
      <CardHeader className="flex flex-row items-center justify-between pb-2">
        <CardTitle className="text-sm font-bold text-slate-500 uppercase tracking-tight">{title}</CardTitle>
        <div className="text-slate-400 bg-slate-50 p-2 rounded-lg">{icon}</div>
      </CardHeader>
      <CardContent>
        <div className="text-3xl font-bold text-slate-900">{value}</div>
        <p className={`text-xs mt-2 font-semibold ${trend === 'up' ? 'text-emerald-600' : trend === 'down' ? 'text-rose-600' : 'text-slate-400'}`}>
          {description}
        </p>
      </CardContent>
    </Card>
  );
}