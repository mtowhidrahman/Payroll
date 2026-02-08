'use client';

import { RoleGuard } from '@/components/RoleGuard';
import { DashboardLayout } from '@/components/DashboardLayout';
import Link from 'next/link';

export default function EmployeeDashboard() {
  return (
    <RoleGuard allowedRoles={['EMPLOYEE']}>
      <DashboardLayout title="Employee Dashboard">
        <div>
          <h2>Employee Dashboard</h2>
          <p>View your profile, salary, and deductions.</p>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '10px', marginTop: '20px' }}>
            <Link href="/payroll/runs" style={{ padding: '10px', border: '1px solid #ddd', textDecoration: 'none', color: 'inherit' }}>
              View Payroll History
            </Link>
          </div>
        </div>
      </DashboardLayout>
    </RoleGuard>
  );
}
