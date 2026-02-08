'use client';

import { RoleGuard } from '@/components/RoleGuard';
import { DashboardLayout } from '@/components/DashboardLayout';
import Link from 'next/link';

export default function AdminDashboard() {
  return (
    <RoleGuard allowedRoles={['ADMIN']}>
      <DashboardLayout title="Admin Dashboard">
        <div style={{ display: 'flex', flexDirection: 'column', gap: '15px' }}>
          <h2>Master Data Management</h2>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
            <Link href="/master-data/grades" style={{ padding: '10px', border: '1px solid #ddd', textDecoration: 'none', color: 'inherit' }}>
              Manage Grades
            </Link>
            <Link href="/master-data/designations" style={{ padding: '10px', border: '1px solid #ddd', textDecoration: 'none', color: 'inherit' }}>
              Manage Designations
            </Link>
            <Link href="/master-data/locations" style={{ padding: '10px', border: '1px solid #ddd', textDecoration: 'none', color: 'inherit' }}>
              Manage Locations
            </Link>
            <Link href="/master-data/employment-types" style={{ padding: '10px', border: '1px solid #ddd', textDecoration: 'none', color: 'inherit' }}>
              Manage Employment Types
            </Link>
          </div>
          <h2 style={{ marginTop: '30px' }}>Payroll Management</h2>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
            <Link href="/payroll/runs" style={{ padding: '10px', border: '1px solid #ddd', textDecoration: 'none', color: 'inherit' }}>
              Payroll Runs
            </Link>
          </div>
        </div>
      </DashboardLayout>
    </RoleGuard>
  );
}
