import { Search, Filter, ShieldCheck, AlertCircle } from 'lucide-react';

const datasets = [
  { id: 1, name: 'Customer Master Data', domain: 'Sales', owner: 'Alice Smith', health: 98, class: 'Confidential' },
  { id: 2, name: 'Q3 Financial Transactions', domain: 'Finance', owner: 'Bob Jones', health: 100, class: 'Highly Restricted' },
  { id: 3, name: 'Website Analytics Logs', domain: 'Marketing', owner: 'Carol White', health: 75, class: 'Public' },
];

export default function Catalog() {
  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold text-gray-900 tracking-tight">Data Catalog</h1>
        <button className="px-4 py-2 bg-primary-600 hover:bg-primary-700 text-white rounded-lg shadow-lg shadow-primary-500/30 transition-all font-medium text-sm">
          Register Dataset
        </button>
      </div>

      {/* Search and Filter */}
      <div className="bg-white p-4 rounded-xl shadow-sm border border-gray-100 flex items-center space-x-4">
        <div className="flex-1 relative">
          <Search className="w-5 h-5 text-gray-400 absolute left-3 top-1/2 transform -translate-y-1/2" />
          <input type="text" placeholder="Search datasets, columns, or tags..." className="w-full pl-10 pr-4 py-2 border border-gray-200 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500 outline-none transition-all" />
        </div>
        <button className="flex items-center space-x-2 px-4 py-2 border border-gray-200 rounded-lg hover:bg-gray-50 text-gray-700 font-medium transition-all">
          <Filter className="w-4 h-4" />
          <span>Filters</span>
        </button>
      </div>

      {/* Dataset Grid */}
      <div className="grid grid-cols-1 gap-4">
        {datasets.map(ds => (
          <div key={ds.id} className="bg-white p-6 rounded-xl shadow-sm border border-gray-100 hover:shadow-md transition-shadow group flex justify-between items-center cursor-pointer">
            <div className="space-y-1">
              <div className="flex items-center space-x-3">
                <h3 className="text-lg font-bold text-gray-900 group-hover:text-primary-600 transition-colors">{ds.name}</h3>
                <span className="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-gray-100 text-gray-600 border border-gray-200">{ds.domain}</span>
                <span className={`px-2.5 py-0.5 rounded-full text-xs font-semibold border ${ds.class === 'Public' ? 'bg-green-50 text-green-700 border-green-200' : 'bg-red-50 text-red-700 border-red-200'}`}>
                  {ds.class}
                </span>
              </div>
              <p className="text-sm text-gray-500">Owned by <span className="font-medium text-gray-700">{ds.owner}</span></p>
            </div>
            <div className="flex items-center space-x-6 text-right">
              <div>
                <p className="text-xs text-gray-500 font-medium mb-1 uppercase tracking-wider">Health Score</p>
                <div className="flex items-center space-x-2">
                  {ds.health > 90 ? <ShieldCheck className="w-5 h-5 text-emerald-500" /> : <AlertCircle className="w-5 h-5 text-amber-500" />}
                  <span className={`text-xl font-bold ${ds.health > 90 ? 'text-emerald-600' : 'text-amber-600'}`}>{ds.health}%</span>
                </div>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
