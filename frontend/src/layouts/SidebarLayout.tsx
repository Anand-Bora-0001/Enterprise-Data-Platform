import { Outlet, Link } from 'react-router-dom';
import { Database, Search, Book, Activity, LayoutDashboard, Settings } from 'lucide-react';

export default function SidebarLayout() {
  return (
    <div className="flex h-screen bg-gray-50 overflow-hidden">
      {/* Sidebar */}
      <div className="w-64 bg-white border-r border-gray-200 shadow-sm flex flex-col">
        <div className="p-6 border-b border-gray-200 flex items-center space-x-3">
          <div className="bg-primary-600 p-2 rounded-lg shadow-md shadow-primary-500/30">
            <Database className="w-6 h-6 text-white" />
          </div>
          <span className="text-xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-primary-900 to-primary-600">
            EnterpriseData
          </span>
        </div>
        
        <nav className="flex-1 p-4 space-y-2 overflow-y-auto">
          <Link to="/" className="flex items-center space-x-3 p-3 rounded-lg text-gray-700 hover:bg-primary-50 hover:text-primary-600 transition-all font-medium">
            <LayoutDashboard className="w-5 h-5" />
            <span>Executive Dashboard</span>
          </Link>
          <Link to="/catalog" className="flex items-center space-x-3 p-3 rounded-lg text-gray-700 hover:bg-primary-50 hover:text-primary-600 transition-all font-medium">
            <Search className="w-5 h-5" />
            <span>Data Catalog</span>
          </Link>
          <Link to="/glossary" className="flex items-center space-x-3 p-3 rounded-lg text-gray-700 hover:bg-primary-50 hover:text-primary-600 transition-all font-medium">
            <Book className="w-5 h-5" />
            <span>Business Glossary</span>
          </Link>
          <Link to="/lineage" className="flex items-center space-x-3 p-3 rounded-lg text-gray-700 hover:bg-primary-50 hover:text-primary-600 transition-all font-medium">
            <Activity className="w-5 h-5" />
            <span>Data Lineage</span>
          </Link>
          <Link to="/quality" className="flex items-center space-x-3 p-3 rounded-lg text-gray-700 hover:bg-primary-50 hover:text-primary-600 transition-all font-medium">
            <Activity className="w-5 h-5" />
            <span>Data Quality</span>
          </Link>
        </nav>
        
        <div className="p-4 border-t border-gray-200">
          <button className="flex items-center space-x-3 p-3 w-full rounded-lg text-gray-600 hover:bg-gray-100 transition-all">
            <Settings className="w-5 h-5" />
            <span>Settings</span>
          </button>
        </div>
      </div>

      {/* Main Content Area */}
      <div className="flex-1 overflow-auto">
        <header className="bg-white/80 backdrop-blur-md border-b border-gray-200 sticky top-0 z-10 px-8 py-4 flex justify-between items-center">
          <h2 className="text-xl font-semibold text-gray-800">Global Overview</h2>
          <div className="flex items-center space-x-4">
             <div className="h-8 w-8 bg-primary-100 rounded-full border border-primary-200 flex items-center justify-center">
                <span className="text-primary-700 font-bold text-sm">JS</span>
             </div>
          </div>
        </header>
        <main className="p-8 max-w-7xl mx-auto">
          <Outlet />
        </main>
      </div>
    </div>
  );
}
