'use client';

import { useState, useEffect } from 'react';
import { useParams, useRouter } from 'next/navigation';
import { DashboardLayout } from '@/components/DashboardLayout';
import { payrollApi } from '@/lib/api';
import { PayrollRun, PayrollEntry } from '@/types';
import { useAuth } from '@/hooks/useAuth';

export default function PayrollRunDetailPage() {
  const params = useParams();
  const router = useRouter();
  const { role } = useAuth();
  const [run, setRun] = useState<PayrollRun | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const isAdmin = role === 'ADMIN';
  const isSupervisor = role === 'SUPERVISOR';

  useEffect(() => {
    if (params.id) {
      loadRun();
    }
  }, [params.id]);

  const loadRun = async () => {
    try {
      setLoading(true);
      const data = await payrollApi.runs.get(Number(params.id));
      setRun(data);
    } catch (err: any) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleApprove = async () => {
    if (!confirm('Approve this payroll run?')) return;
    try {
      await payrollApi.runs.approve(Number(params.id));
      loadRun();
    } catch (err: any) {
      setError(err.message);
    }
  };

  const handleLock = async () => {
    if (!confirm('Lock this payroll run? This action cannot be undone.')) return;
    try {
      await payrollApi.runs.lock(Number(params.id));
      loadRun();
    } catch (err: any) {
      setError(err.message);
    }
  };

  if (loading) return <DashboardLayout title="Payroll Run"><div>Loading...</div></DashboardLayout>;
  if (error) return <DashboardLayout title="Payroll Run"><div style={{ color: 'red' }}>{error}</div></DashboardLayout>;
  if (!run) return <DashboardLayout title="Payroll Run"><div>Payroll run not found</div></DashboardLayout>;

  return (
    <DashboardLayout title={`Payroll Run ${run.month}/${run.year}`}>
      <div>
        <div style={{ marginBottom: '20px' }}>
          <button onClick={() => router.back()} style={{ marginBottom: '10px', padding: '8px 16px', backgroundColor: '#6c757d', color: 'white', border: 'none', cursor: 'pointer' }}>
            Back
          </button>
          <div style={{ display: 'flex', gap: '10px', marginTop: '10px' }}>
            <div><strong>Status:</strong> {run.status}</div>
            <div><strong>Total Employees:</strong> {run.total_employees || 0}</div>
            <div><strong>Total Amount:</strong> ৳{run.total_amount?.toLocaleString() || '0'}</div>
          </div>
          {run.status === 'DRAFT' && (isSupervisor || isAdmin) && (
            <button onClick={handleApprove} style={{ marginTop: '10px', padding: '8px 16px', backgroundColor: '#28a745', color: 'white', border: 'none', cursor: 'pointer' }}>
              Approve
            </button>
          )}
          {run.status === 'APPROVED' && (isSupervisor || isAdmin) && (
            <button onClick={handleLock} style={{ marginTop: '10px', padding: '8px 16px', backgroundColor: '#6c757d', color: 'white', border: 'none', cursor: 'pointer' }}>
              Lock Payroll
            </button>
          )}
        </div>

        {error && <div style={{ color: 'red', marginBottom: '10px' }}>{error}</div>}

        <h3>Payroll Entries</h3>
        <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: '12px' }}>
          <thead>
            <tr style={{ borderBottom: '2px solid #ddd' }}>
              <th style={{ padding: '8px', textAlign: 'left' }}>Employee</th>
              <th style={{ padding: '8px', textAlign: 'right' }}>Basic</th>
              <th style={{ padding: '8px', textAlign: 'right' }}>Allowances</th>
              <th style={{ padding: '8px', textAlign: 'right' }}>Gross</th>
              <th style={{ padding: '8px', textAlign: 'right' }}>Tax</th>
              <th style={{ padding: '8px', textAlign: 'right' }}>PF</th>
              <th style={{ padding: '8px', textAlign: 'right' }}>Deductions</th>
              <th style={{ padding: '8px', textAlign: 'right' }}>Net</th>
            </tr>
          </thead>
          <tbody>
            {run.entries?.map((entry: PayrollEntry) => (
              <tr key={entry.id} style={{ borderBottom: '1px solid #ddd' }}>
                <td style={{ padding: '8px' }}>{entry.employee?.user_name || entry.employee?.employee_id}</td>
                <td style={{ padding: '8px', textAlign: 'right' }}>৳{entry.basic_salary.toLocaleString()}</td>
                <td style={{ padding: '8px', textAlign: 'right' }}>৳{entry.total_allowances.toLocaleString()}</td>
                <td style={{ padding: '8px', textAlign: 'right' }}>৳{entry.gross_salary.toLocaleString()}</td>
                <td style={{ padding: '8px', textAlign: 'right' }}>৳{entry.tax_amount.toLocaleString()}</td>
                <td style={{ padding: '8px', textAlign: 'right' }}>৳{entry.pf_employee.toLocaleString()}</td>
                <td style={{ padding: '8px', textAlign: 'right' }}>৳{entry.total_deductions.toLocaleString()}</td>
                <td style={{ padding: '8px', textAlign: 'right', fontWeight: 'bold' }}>৳{entry.net_payable.toLocaleString()}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </DashboardLayout>
  );
}
