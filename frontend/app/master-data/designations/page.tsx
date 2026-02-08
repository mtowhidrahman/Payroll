'use client';

import { useState, useEffect } from 'react';
import { DashboardLayout } from '@/components/DashboardLayout';
import { masterDataApi } from '@/lib/api';
import { Designation, Grade } from '@/types';
import { useAuth } from '@/hooks/useAuth';

export default function DesignationsPage() {
  const { role } = useAuth();
  const [designations, setDesignations] = useState<Designation[]>([]);
  const [grades, setGrades] = useState<Grade[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [showForm, setShowForm] = useState(false);
  const [editing, setEditing] = useState<Designation | null>(null);
  const [formData, setFormData] = useState({ name: '', code: '', grade: '', description: '', is_active: true });

  const isAdmin = role === 'ADMIN';

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      setLoading(true);
      const [desigData, gradesData] = await Promise.all([
        masterDataApi.designations.list(),
        masterDataApi.grades.list(),
      ]);
      setDesignations(desigData.results || desigData);
      setGrades(gradesData.results || gradesData);
    } catch (err: any) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      if (editing) {
        await masterDataApi.designations.update(editing.id, { ...formData, grade: Number(formData.grade) });
      } else {
        await masterDataApi.designations.create({ ...formData, grade: Number(formData.grade) });
      }
      setShowForm(false);
      setEditing(null);
      setFormData({ name: '', code: '', grade: '', description: '', is_active: true });
      loadData();
    } catch (err: any) {
      setError(err.message);
    }
  };

  const handleEdit = (designation: Designation) => {
    setEditing(designation);
    setFormData({
      name: designation.name,
      code: designation.code,
      grade: String(designation.grade),
      description: designation.description || '',
      is_active: designation.is_active,
    });
    setShowForm(true);
  };

  const handleDelete = async (id: number) => {
    if (!confirm('Are you sure you want to delete this designation?')) return;
    try {
      await masterDataApi.designations.delete(id);
      loadData();
    } catch (err: any) {
      setError(err.message);
    }
  };

  return (
    <DashboardLayout title="Designations Management">
      <div>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
          <h2>Designations</h2>
          {isAdmin && (
            <button
              onClick={() => {
                setShowForm(!showForm);
                setEditing(null);
                setFormData({ name: '', code: '', grade: '', description: '', is_active: true });
              }}
              style={{ padding: '8px 16px', backgroundColor: '#0070f3', color: 'white', border: 'none', cursor: 'pointer' }}
            >
              {showForm ? 'Cancel' : 'Add Designation'}
            </button>
          )}
        </div>

        {error && <div style={{ color: 'red', marginBottom: '10px' }}>{error}</div>}

        {showForm && isAdmin && (
          <form onSubmit={handleSubmit} style={{ marginBottom: '20px', padding: '15px', border: '1px solid #ddd' }}>
            <h3>{editing ? 'Edit Designation' : 'Add Designation'}</h3>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
              <input
                type="text"
                placeholder="Name"
                value={formData.name}
                onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                required
                style={{ padding: '8px' }}
              />
              <input
                type="text"
                placeholder="Code"
                value={formData.code}
                onChange={(e) => setFormData({ ...formData, code: e.target.value })}
                required
                style={{ padding: '8px' }}
              />
              <select
                value={formData.grade}
                onChange={(e) => setFormData({ ...formData, grade: e.target.value })}
                required
                style={{ padding: '8px' }}
              >
                <option value="">Select Grade</option>
                {grades.map((grade) => (
                  <option key={grade.id} value={grade.id}>
                    {grade.code} - {grade.name}
                  </option>
                ))}
              </select>
              <textarea
                placeholder="Description"
                value={formData.description}
                onChange={(e) => setFormData({ ...formData, description: e.target.value })}
                style={{ padding: '8px' }}
              />
              <label>
                <input
                  type="checkbox"
                  checked={formData.is_active}
                  onChange={(e) => setFormData({ ...formData, is_active: e.target.checked })}
                />
                Active
              </label>
              <button type="submit" style={{ padding: '8px', backgroundColor: '#28a745', color: 'white', border: 'none', cursor: 'pointer' }}>
                {editing ? 'Update' : 'Create'}
              </button>
            </div>
          </form>
        )}

        {loading ? (
          <div>Loading...</div>
        ) : (
          <table style={{ width: '100%', borderCollapse: 'collapse' }}>
            <thead>
              <tr style={{ borderBottom: '2px solid #ddd' }}>
                <th style={{ padding: '10px', textAlign: 'left' }}>Code</th>
                <th style={{ padding: '10px', textAlign: 'left' }}>Name</th>
                <th style={{ padding: '10px', textAlign: 'left' }}>Grade</th>
                <th style={{ padding: '10px', textAlign: 'left' }}>Status</th>
                {isAdmin && <th style={{ padding: '10px', textAlign: 'left' }}>Actions</th>}
              </tr>
            </thead>
            <tbody>
              {designations.map((designation) => (
                <tr key={designation.id} style={{ borderBottom: '1px solid #ddd' }}>
                  <td style={{ padding: '10px' }}>{designation.code}</td>
                  <td style={{ padding: '10px' }}>{designation.name}</td>
                  <td style={{ padding: '10px' }}>{designation.grade_name || '-'}</td>
                  <td style={{ padding: '10px' }}>{designation.is_active ? 'Active' : 'Inactive'}</td>
                  {isAdmin && (
                    <td style={{ padding: '10px' }}>
                      <button
                        onClick={() => handleEdit(designation)}
                        style={{ marginRight: '5px', padding: '5px 10px', backgroundColor: '#ffc107', border: 'none', cursor: 'pointer' }}
                      >
                        Edit
                      </button>
                      <button
                        onClick={() => handleDelete(designation.id)}
                        style={{ padding: '5px 10px', backgroundColor: '#dc3545', color: 'white', border: 'none', cursor: 'pointer' }}
                      >
                        Delete
                      </button>
                    </td>
                  )}
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </DashboardLayout>
  );
}
