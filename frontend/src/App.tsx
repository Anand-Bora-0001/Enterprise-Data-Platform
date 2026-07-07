import { BrowserRouter, Routes, Route } from 'react-router-dom';
import SidebarLayout from './layouts/SidebarLayout';
import Dashboard from './pages/Dashboard';
import Catalog from './pages/Catalog';
import Glossary from './pages/Glossary';
import Lineage from './pages/Lineage';
import Quality from './pages/Quality';

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<SidebarLayout />}>
          <Route index element={<Dashboard />} />
          <Route path="catalog" element={<Catalog />} />
          <Route path="glossary" element={<Glossary />} />
          <Route path="lineage" element={<Lineage />} />
          <Route path="quality" element={<Quality />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}

export default App
