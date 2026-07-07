import { Network, ArrowRight } from 'lucide-react';

export default function Lineage() {
  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold text-gray-900 tracking-tight">Data Lineage</h1>
        <button className="px-4 py-2 bg-primary-600 hover:bg-primary-700 text-white rounded-lg shadow-lg shadow-primary-500/30 transition-all font-medium text-sm">
          Run Scan
        </button>
      </div>

      <div className="bg-gray-50 border border-gray-200 rounded-xl h-[600px] flex items-center justify-center p-8 relative overflow-hidden">
         {/* Fake Graph Nodes */}
         <div className="absolute top-1/2 left-24 transform -translate-y-1/2">
            <div className="bg-white p-4 rounded-xl border border-gray-200 shadow-md w-48 text-center">
               <Network className="w-8 h-8 text-indigo-500 mx-auto mb-2" />
               <p className="font-bold text-gray-900">PostgreSQL (CRM)</p>
               <p className="text-xs text-gray-500">users_table</p>
            </div>
         </div>
         
         <ArrowRight className="absolute top-1/2 left-72 transform -translate-y-1/2 w-12 h-12 text-gray-300" />
         
         <div className="absolute top-1/3 left-1/2 transform -translate-x-1/2 -translate-y-1/2">
            <div className="bg-white p-4 rounded-xl border border-gray-200 shadow-md w-48 text-center ring-2 ring-primary-500">
               <Network className="w-8 h-8 text-primary-600 mx-auto mb-2" />
               <p className="font-bold text-gray-900">Airflow DAG</p>
               <p className="text-xs text-gray-500">transform_users</p>
            </div>
         </div>
         
         <ArrowRight className="absolute top-[40%] right-[32%] transform -translate-y-1/2 rotate-45 w-12 h-12 text-gray-300" />
         <ArrowRight className="absolute top-[60%] right-[32%] transform -translate-y-1/2 -rotate-45 w-12 h-12 text-gray-300" />
         
         <div className="absolute top-[20%] right-24 transform -translate-y-1/2">
            <div className="bg-white p-4 rounded-xl border border-gray-200 shadow-md w-48 text-center">
               <Network className="w-8 h-8 text-emerald-500 mx-auto mb-2" />
               <p className="font-bold text-gray-900">Snowflake</p>
               <p className="text-xs text-gray-500">dim_customers</p>
            </div>
         </div>
         
         <div className="absolute top-[80%] right-24 transform -translate-y-1/2">
            <div className="bg-white p-4 rounded-xl border border-gray-200 shadow-md w-48 text-center">
               <Network className="w-8 h-8 text-rose-500 mx-auto mb-2" />
               <p className="font-bold text-gray-900">PowerBI</p>
               <p className="text-xs text-gray-500">Exec Dashboard</p>
            </div>
         </div>
         
      </div>
    </div>
  );
}
