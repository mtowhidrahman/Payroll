'use client';

import { useState, useEffect } from 'react';
import { DashboardLayout } from '@/components/DashboardLayout';
import { RoleGuard } from '@/components/RoleGuard';
import { payrollApi } from '@/lib/api';
import { useAuth } from '@/hooks/useAuth';
import { PayrollRun } from '@/types';
import Link from 'next/link';

export default function PayrollRunsPage() {
  const { role } = useAuth();
  const [runs, setRuns] = useState<PayrollRun[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [showCreateForm, setShowCreateForm] = useState(false);
  const [month, setMonth] = useState(new Date().getMonth() + 1);
  const [year, setYear] = useState(new Date().getFullYear());

  const isAdmin = role === 'ADMIN';
  const isSupervisor = role === 'SUPERVISOR';

  useEffect(() => {
    loadRuns();
  }, []);

  const loadRuns = async () => {
    try {
      setLoading(true);
      const data = await payrollApi.runs.list();
      setRuns(data.results || data);
    } catch (err: any) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleCreate = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await payrollApi.runs.create(month, year);
      setShowCreateForm(false);
      loadRuns();
    } catch (err: any) {
      setError(err.message);
    }
  };

  const handleApprove = async (id: number) => {
    if (!confirm('Approve this payroll run?')) return;
    try {
      await payrollApi.runs.approve(id);
      loadRuns();
    } catch (err: any) {
      setError(err.message);
    }
  };

  const handleLock = async (id: number) => {
    if (!confirm('Lock this payroll run? This action cannot be undone.')) return;
    try {
      await payrollApi.runs.lock(id);
      loadRuns();
    } catch (err: any) {
      setError(err.message);
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'DRAFT': return '#ffc107';
      case 'APPROVED': return '#28a745';
      case 'LOCKED': return '#6c757d';
      case 'PENDING_APPROVAL': return '#17a2b8';
      default: return '#dc3545';
    }
  };

  return (
    <RoleGuard allowedRoles={['ADMIN', 'SUPERVISOR', 'EMPLOYEE']}>
      <DashboardLayout title="Payroll Runs">
        <div>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
            <h2>Payroll Runs</h2>
            {isAdmin && (
              <button
                onClick={() => setShowCreateForm(!showCreateForm)}
                style={{ padding: '8px 16px', backgroundColor: '#0070f3', color: 'white', border: 'none', cursor: 'pointer' }}
              >
                {showCreateForm ? 'Cancel' : 'Create Payroll Run'}
              </button>
            )}
          </div>

          {error && <div style={{ color: 'red', marginBottom: '10px' }}>{error}</div>}

          {showCreateForm && isAdmin && (
            <form onSubmit={handleCreate} style={{ marginBottom: '20px', padding: '15px', border: '1px solid #ddd' }}>
              <h3>Create New Payroll Run</h3>
              <div style={{ display: 'flex', gap: '10px', alignItems: 'center' }}>
                <div>
                  <label>Month:</label>
                  <input
                    type="number"
                    min="1"
                    max="12"
                    value={month}
                    onChange={(e) => setMonth(Number(e.target.value))}
                    required
                    style={{ padding: '8px', marginLeft: '5px' }}
                  />
                </div>
                <div>
                  <label>Year:</label>
                  <input
                    type="number"
                    min="2020"
                    max="2100"
                    value={year}
                    onChange={(e) => setYear(Number(e.target.value))}
                    required
                    style={{ padding: '8px', marginLeft: '5px' }}
                  />
                </div>
                <button type="submit" style={{ padding: '8px 16px', backgroundColor: '#28a745', color: 'white', border: 'none', cursor: 'pointer' }}>
                  Create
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
                  <th style={{ padding: '10px', textAlign: 'left' }}>Month/Year</th>
                  <th style={{ padding: '10px', textAlign: 'left' }}>Status</th>
                  <th style={{ padding: '10px', textAlign: 'left' }}>Employees</th>
                  <th style={{ padding: '10px', textAlign: 'left' }}>Total Amount</th>
                  <th style={{ padding: '10px', textAlign: 'left' }}>Created By</th>
                  <th style={{ padding: '10px', textAlign: 'left' }}>Actions</th>
                </tr>
              </thead>
              <tbody>
                {runs.map((run) => (
                  <tr key={run.id} style={{ borderBottom: '1px solid #ddd' }}>
                    <td style={{ padding: '10px' }}>
                      <Link href={`/payroll/runs/${run.id}`} style={{ textDecoration: 'none', color: '#0070f3' }}>
                        {run.month}/{run.year}
                      </Link>
                    </td>
                    <td style={{ padding: '10px' }}>
                      <span style={{ 
                        padding: '4px 8px', 
                        backgroundColor: getStatusColor(run.status),
                        color: 'white',
                        borderRadius: '4px',
                        fontSize: '12px'
                      }}>
                        {run.status}
                      </span>
                    </td>
                    <td style={{ padding: '10px' }}>{run.total_employees || 0}</td>
                    <td style={{ padding: '10px' }}>৳{run.total_amount?.toLocaleString() || '0'}</td>
                    <td style={{ padding: '10px' }}>{run.created_by_name || '-'}</td>
                    <td style={{ padding: '10px' }}>
                      <Link href={`/payroll/runs/${run.id}`} style={{ marginRight: '5px', textDecoration: 'none' }}>View</Link>
                      {run.status === 'DRAFT' && (isSupervisor || isAdmin) && (
                        <button
                          onClick={() => handleApprove(run.id)}
                          style={{ marginRight: '5px', padding: '5px 10px', backgroundColor: '#28a745', color: 'white', border: 'none', cursor: 'pointer' }}
                        >
                          Approve
                        </button>
                      )}
                      {run.status === 'APPROVED' && (isSupervisor || isAdmin) && (
                        <button
                          onClick={() => handleLock(run.id)}
                          style={{ padding: '5px 10px', backgroundColor: '#6c757d', color: 'white', border: 'none', cursor: 'pointer' }}
                        >
                          Lock
                        </button>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </div>
      </DashboardLayout>
    </RoleGuard>
  );
}
