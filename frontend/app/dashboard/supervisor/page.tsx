'use client';

import { RoleGuard } from '@/components/RoleGuard';
import { DashboardLayout } from '@/components/DashboardLayout';
import Link from 'next/link';

export default function SupervisorDashboard() {
  return (
    <RoleGuard allowedRoles={['SUPERVISOR']}>
      <DashboardLayout title="Supervisor Dashboard">
        <div>
          <h2>Supervisor Dashboard</h2>
          <p>View assigned employees and approve requests.</p>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '10px', marginTop: '20px' }}>
            <Link href="/payroll/runs" style={{ padding: '10px', border: '1px solid #ddd', textDecoration: 'none', color: 'inherit' }}>
              Approve Payroll Runs
            </Link>
          </div>
        </div>
      </DashboardLayout>
    </RoleGuard>
  );
}
