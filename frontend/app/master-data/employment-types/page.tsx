'use client';

import { useState, useEffect } from 'react';
import { DashboardLayout } from '@/components/DashboardLayout';
import { masterDataApi } from '@/lib/api';
import { EmploymentType } from '@/types';
import { useAuth } from '@/hooks/useAuth';

export default function EmploymentTypesPage() {
  const { role } = useAuth();
  const [employmentTypes, setEmploymentTypes] = useState<EmploymentType[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [showForm, setShowForm] = useState(false);
  const [editing, setEditing] = useState<EmploymentType | null>(null);
  const [formData, setFormData] = useState({ name: '', code: '', description: '', is_active: true });

  const isAdmin = role === 'ADMIN';

  useEffect(() => {
    loadEmploymentTypes();
  }, []);

  const loadEmploymentTypes = async () => {
    try {
      setLoading(true);
      const data = await masterDataApi.employmentTypes.list();
      setEmploymentTypes(data.results || data);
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
        await masterDataApi.employmentTypes.update(editing.id, formData);
      } else {
        await masterDataApi.employmentTypes.create(formData);
      }
      setShowForm(false);
      setEditing(null);
      setFormData({ name: '', code: '', description: '', is_active: true });
      loadEmploymentTypes();
    } catch (err: any) {
      setError(err.message);
    }
  };

  const handleEdit = (employmentType: EmploymentType) => {
    setEditing(employmentType);
    setFormData({
      name: employmentType.name,
      code: employmentType.code,
      description: employmentType.description || '',
      is_active: employmentType.is_active,
    });
    setShowForm(true);
  };

  const handleDelete = async (id: number) => {
    if (!confirm('Are you sure you want to delete this employment type?')) return;
    try {
      await masterDataApi.employmentTypes.delete(id);
      loadEmploymentTypes();
    } catch (err: any) {
      setError(err.message);
    }
  };

  return (
    <DashboardLayout title="Employment Types Management">
      <div>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
          <h2>Employment Types</h2>
          {isAdmin && (
            <button
              onClick={() => {
                setShowForm(!showForm);
                setEditing(null);
                setFormData({ name: '', code: '', description: '', is_active: true });
              }}
              style={{ padding: '8px 16px', backgroundColor: '#0070f3', color: 'white', border: 'none', cursor: 'pointer' }}
            >
              {showForm ? 'Cancel' : 'Add Employment Type'}
            </button>
          )}
        </div>

        {error && <div style={{ color: 'red', marginBottom: '10px' }}>{error}</div>}

        {showForm && isAdmin && (
          <form onSubmit={handleSubmit} style={{ marginBottom: '20px', padding: '15px', border: '1px solid #ddd' }}>
            <h3>{editing ? 'Edit Employment Type' : 'Add Employment Type'}</h3>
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
              {employmentTypes.map((employmentType) => (
                <tr key={employmentType.id} style={{ borderBottom: '1px solid #ddd' }}>
                  <td style={{ padding: '10px' }}>{employmentType.code}</td>
                  <td style={{ padding: '10px' }}>{employmentType.name}</td>
                  <td style={{ padding: '10px' }}>{employmentType.description || '-'}</td>
                  <td style={{ padding: '10px' }}>{employmentType.is_active ? 'Active' : 'Inactive'}</td>
                  {isAdmin && (
                    <td style={{ padding: '10px' }}>
                      <button
                        onClick={() => handleEdit(employmentType)}
                        style={{ marginRight: '5px', padding: '5px 10px', backgroundColor: '#ffc107', border: 'none', cursor: 'pointer' }}
                      >
                        Edit
                      </button>
                      <button
                        onClick={() => handleDelete(employmentType.id)}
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
