import { BarChart, Users, Database, ShieldAlert } from 'lucide-react';

const stats = [
  { label: 'Total Datasets', value: '1,248', icon: Database, color: 'text-blue-500', bg: 'bg-blue-100' },
  { label: 'Business Terms', value: '3,842', icon: Users, color: 'text-indigo-500', bg: 'bg-indigo-100' },
  { label: 'Quality Score', value: '94%', icon: BarChart, color: 'text-emerald-500', bg: 'bg-emerald-100' },
  { label: 'Active Alerts', value: '12', icon: ShieldAlert, color: 'text-rose-500', bg: 'bg-rose-100' },
];

export default function Dashboard() {
  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold text-gray-900 tracking-tight">Executive Dashboard</h1>
        <button className="px-4 py-2 bg-primary-600 hover:bg-primary-700 text-white rounded-lg shadow-lg shadow-primary-500/30 transition-all font-medium text-sm">
          Generate Report
        </button>
      </div>
      
      {/* KPI Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {stats.map((stat, idx) => (
          <div key={idx} className="bg-white rounded-2xl p-6 shadow-sm border border-gray-100 hover:shadow-md transition-shadow group cursor-default">
            <div className="flex justify-between items-start">
              <div>
                <p className="text-sm font-medium text-gray-500 mb-1">{stat.label}</p>
                <h3 className="text-3xl font-bold text-gray-900 group-hover:text-primary-600 transition-colors">{stat.value}</h3>
              </div>
              <div className={`p-3 rounded-xl ${stat.bg}`}>
                <stat.icon className={`w-6 h-6 ${stat.color}`} />
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Main Charts Area */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 bg-white rounded-2xl shadow-sm border border-gray-100 p-6 min-h-[400px]">
          <h3 className="text-lg font-bold text-gray-900 mb-4">Dataset Growth (30 Days)</h3>
          <div className="w-full h-64 bg-gray-50 rounded-xl flex items-center justify-center border border-dashed border-gray-200">
             <span className="text-gray-400 font-medium">[Chart Component Placeholder]</span>
          </div>
        </div>
        <div className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6 min-h-[400px]">
          <h3 className="text-lg font-bold text-gray-900 mb-4">Recent Activity</h3>
          <div className="space-y-4">
             {[1, 2, 3, 4].map(i => (
                <div key={i} className="flex items-center space-x-4">
                  <div className="w-2 h-2 rounded-full bg-primary-500"></div>
                  <div>
                    <p className="text-sm font-medium text-gray-800">Customer Churn Model updated</p>
                    <p className="text-xs text-gray-500">2 hours ago by Data Science Team</p>
                  </div>
                </div>
             ))}
          </div>
        </div>
      </div>
    </div>
  );
}
