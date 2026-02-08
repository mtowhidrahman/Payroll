'use client';

import { useState, useEffect } from 'react';
import { RoleGuard } from '@/components/RoleGuard';
import { DashboardLayout } from '@/components/DashboardLayout';
import { masterDataApi } from '@/lib/api';
import { Grade } from '@/types';
import { useAuth } from '@/hooks/useAuth';

export default function GradesPage() {
  const { role } = useAuth();
  const [grades, setGrades] = useState<Grade[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [showForm, setShowForm] = useState(false);
  const [editing, setEditing] = useState<Grade | null>(null);
  const [formData, setFormData] = useState({ name: '', code: '', description: '', is_active: true });

  const isAdmin = role === 'ADMIN';

  useEffect(() => {
    loadGrades();
  }, []);

  const loadGrades = async () => {
    try {
      setLoading(true);
      const data = await masterDataApi.grades.list();
      setGrades(data.results || data);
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
        await masterDataApi.grades.update(editing.id, formData);
      } else {
        await masterDataApi.grades.create(formData);
      }
      setShowForm(false);
      setEditing(null);
      setFormData({ name: '', code: '', description: '', is_active: true });
      loadGrades();
    } catch (err: any) {
      setError(err.message);
    }
  };

  const handleEdit = (grade: Grade) => {
    setEditing(grade);
    setFormData({
      name: grade.name,
      code: grade.code,
      description: grade.description || '',
      is_active: grade.is_active,
    });
    setShowForm(true);
  };

  const handleDelete = async (id: number) => {
    if (!confirm('Are you sure you want to delete this grade?')) return;
    try {
      await masterDataApi.grades.delete(id);
      loadGrades();
    } catch (err: any) {
      setError(err.message);
    }
  };

  return (
    <DashboardLayout title="Grades Management">
      <div>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
          <h2>Grades</h2>
          {isAdmin && (
            <button
              onClick={() => {
                setShowForm(!showForm);
                setEditing(null);
                setFormData({ name: '', code: '', description: '', is_active: true });
              }}
              style={{ padding: '8px 16px', backgroundColor: '#0070f3', color: 'white', border: 'none', cursor: 'pointer' }}
            >
              {showForm ? 'Cancel' : 'Add Grade'}
            </button>
          )}
        </div>

        {error && <div style={{ color: 'red', marginBottom: '10px' }}>{error}</div>}

        {showForm && isAdmin && (
          <form onSubmit={handleSubmit} style={{ marginBottom: '20px', padding: '15px', border: '1px solid #ddd' }}>
            <h3>{editing ? 'Edit Grade' : 'Add Grade'}</h3>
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
                <th style={{ padding: '10px', textAlign: 'left' }}>Description</th>
                <th style={{ padding: '10px', textAlign: 'left' }}>Status</th>
                {isAdmin && <th style={{ padding: '10px', textAlign: 'left' }}>Actions</th>}
              </tr>
            </thead>
            <tbody>
              {grades.map((grade) => (
                <tr key={grade.id} style={{ borderBottom: '1px solid #ddd' }}>
                  <td style={{ padding: '10px' }}>{grade.code}</td>
                  <td style={{ padding: '10px' }}>{grade.name}</td>
                  <td style={{ padding: '10px' }}>{grade.description || '-'}</td>
                  <td style={{ padding: '10px' }}>{grade.is_active ? 'Active' : 'Inactive'}</td>
                  {isAdmin && (
                    <td style={{ padding: '10px' }}>
                      <button
                        onClick={() => handleEdit(grade)}
                        style={{ marginRight: '5px', padding: '5px 10px', backgroundColor: '#ffc107', border: 'none', cursor: 'pointer' }}
                      >
                        Edit
                      </button>
                      <button
                        onClick={() => handleDelete(grade.id)}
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
