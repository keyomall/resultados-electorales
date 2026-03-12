import { useState, useEffect } from 'react';
import axios from 'axios';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { Map, Users, Database, Activity } from 'lucide-react';

// Define types
interface Resultado {
  siglas: string;
  nombre: string;
  total_votos: number;
}

interface Municipio {
  id: number;
  nombre: string;
}

const Dashboard = () => {
  const [municipios, setMunicipios] = useState<Municipio[]>([]);
  const [selectedMunicipio, setSelectedMunicipio] = useState<number | null>(null);
  const [resultados, setResultados] = useState<Resultado[]>([]);
  const [distritoResultados, setDistritoResultados] = useState<Resultado[]>([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchMunicipios();
    fetchDistrito9();
  }, []);

  useEffect(() => {
    if (selectedMunicipio) {
      fetchResultadosMunicipio(selectedMunicipio);
    }
  }, [selectedMunicipio]);

  const fetchMunicipios = async () => {
    try {
      const res = await axios.get('http://localhost:8080/municipios');
      setMunicipios(res.data);
    } catch (error) {
      console.error("Error fetching municipios:", error);
    }
  };

  const fetchDistrito9 = async () => {
    try {
      const res = await axios.get('http://localhost:8080/resultados/distrito/federal/9');
      setDistritoResultados(res.data.resultados);
    } catch (error) {
      console.error("Error fetching distrito 9:", error);
    }
  };

  const fetchResultadosMunicipio = async (id: number) => {
    setLoading(true);
    try {
      const res = await axios.get(`http://localhost:8080/resultados/municipio/${id}`);
      setResultados(res.data.resultados);
    } catch (error) {
      console.error("Error fetching resultados:", error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      {/* Header */}
      <header className="mb-8 flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold text-pt-red">Sistema de Inteligencia Electoral (PT)</h1>
          <p className="text-gray-600">Análisis del Distrito Federal 09 - Uruapan, Michoacán</p>
        </div>
        <div className="flex space-x-4">
          <div className="bg-white p-3 rounded-lg shadow-sm border border-gray-200 flex items-center space-x-2">
            <Activity className="text-pt-red" size={20} />
            <span className="font-semibold text-gray-700">Estado: Activo</span>
          </div>
        </div>
      </header>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <div className="bg-white p-6 rounded-xl shadow-md border-l-4 border-pt-gold">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm text-gray-500 font-medium">Municipios Analizados</p>
              <h3 className="text-2xl font-bold text-gray-800">{municipios.length}</h3>
            </div>
            <Map className="text-pt-gold" size={32} />
          </div>
        </div>
        <div className="bg-white p-6 rounded-xl shadow-md border-l-4 border-pt-red">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm text-gray-500 font-medium">Partidos Registrados</p>
              <h3 className="text-2xl font-bold text-gray-800">12</h3>
            </div>
            <Users className="text-pt-red" size={32} />
          </div>
        </div>
        <div className="bg-white p-6 rounded-xl shadow-md border-l-4 border-blue-500">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm text-gray-500 font-medium">Fuente de Datos</p>
              <h3 className="text-lg font-bold text-gray-800">IEM 2017-2018</h3>
            </div>
            <Database className="text-blue-500" size={32} />
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        
        {/* Chart Section - Distrito Federal */}
        <div className="bg-white p-6 rounded-xl shadow-md">
          <h2 className="text-xl font-bold text-gray-800 mb-4 border-b pb-2">Resultados Agregados Distrito Federal 09</h2>
          <div className="h-80 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={distritoResultados}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="siglas" />
                <YAxis />
                <Tooltip />
                <Legend />
                <Bar dataKey="total_votos" fill="#D92027" name="Votos" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Filters & Detailed View */}
        <div className="bg-white p-6 rounded-xl shadow-md">
          <h2 className="text-xl font-bold text-gray-800 mb-4 border-b pb-2">Detalle por Municipio</h2>
          
          <div className="mb-6">
            <label className="block text-sm font-medium text-gray-700 mb-2">Seleccionar Municipio</label>
            <select 
              className="w-full border-gray-300 rounded-md shadow-sm focus:ring-pt-red focus:border-pt-red p-2 border"
              onChange={(e) => setSelectedMunicipio(Number(e.target.value))}
              value={selectedMunicipio || ''}
            >
              <option value="">-- Seleccione --</option>
              {municipios.map(m => (
                <option key={m.id} value={m.id}>{m.nombre}</option>
              ))}
            </select>
          </div>

          {loading ? (
            <div className="text-center py-10 text-gray-500">Cargando datos...</div>
          ) : selectedMunicipio && resultados.length > 0 ? (
            <div className="h-64 w-full">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={resultados} layout="vertical">
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis type="number" />
                  <YAxis dataKey="siglas" type="category" width={50} />
                  <Tooltip />
                  <Bar dataKey="total_votos" fill="#F4C430" name="Votos" />
                </BarChart>
              </ResponsiveContainer>
            </div>
          ) : (
            <div className="text-center py-10 text-gray-400">
              Seleccione un municipio para ver el desglose
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
