import { Activity, CheckCircle, XCircle } from 'lucide-react';

const rules = [
  { id: 1, dataset: 'Customer Master Data', column: 'email', type: 'Not Null', passed: true, scanned: 50000, failed: 0 },
  { id: 2, dataset: 'Q3 Financial Transactions', column: 'amount', type: 'Range > 0', passed: false, scanned: 12000, failed: 4 },
  { id: 3, dataset: 'Website Analytics Logs', column: 'session_id', type: 'Unique', passed: true, scanned: 150000, failed: 0 },
];

export default function Quality() {
  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold text-gray-900 tracking-tight">Data Quality</h1>
        <button className="px-4 py-2 bg-primary-600 hover:bg-primary-700 text-white rounded-lg shadow-lg shadow-primary-500/30 transition-all font-medium text-sm">
          New Validation Rule
        </button>
      </div>

      <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-6 mb-6">
         <h2 className="text-lg font-bold text-gray-900 mb-4 flex items-center"><Activity className="w-5 h-5 mr-2 text-primary-600" /> System Health</h2>
         <div className="w-full h-4 bg-gray-100 rounded-full overflow-hidden">
            <div className="h-full bg-emerald-500 w-[94%]"></div>
         </div>
         <p className="text-sm text-gray-500 mt-2">94% of validation rules passing across all domains.</p>
      </div>

      <div className="grid grid-cols-1 gap-4">
        {rules.map((rule) => (
          <div key={rule.id} className="bg-white p-5 rounded-xl shadow-sm border border-gray-100 hover:shadow-md transition-all flex justify-between items-center">
            <div className="flex items-center space-x-4">
               {rule.passed ? (
                 <div className="bg-emerald-100 p-2 rounded-full"><CheckCircle className="w-6 h-6 text-emerald-600" /></div>
               ) : (
                 <div className="bg-rose-100 p-2 rounded-full"><XCircle className="w-6 h-6 text-rose-600" /></div>
               )}
               <div>
                  <h3 className="text-lg font-bold text-gray-900">{rule.dataset} <span className="text-gray-400 font-normal mx-2">/</span> {rule.column}</h3>
                  <p className="text-sm text-gray-500">Rule: <span className="font-semibold text-gray-700">{rule.type}</span></p>
               </div>
            </div>
            <div className="text-right">
               <p className="text-sm text-gray-500 font-medium">Scanned: {rule.scanned.toLocaleString()}</p>
               <p className={`text-sm font-bold ${rule.failed > 0 ? 'text-rose-600' : 'text-emerald-600'}`}>Failed: {rule.failed}</p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
