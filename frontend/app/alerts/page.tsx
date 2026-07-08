'use client'

import React, { useState } from 'react'
import { Bell, Plus, Pause, Play, Trash2, Edit2 } from 'lucide-react'
import { Navbar } from '@/components/layout/Navbar'
import { Footer } from '@/components/layout/Footer'
import { Card, CardContent, CardHeader } from '@/components/ui/Card'
import { Button } from '@/components/ui/Button'
import { EmptyState } from '@/components/shared/EmptyState'
import { Modal } from '@/components/ui/Modal'
import { Input } from '@/components/ui/Input'

interface Alert {
  id: number
  product: string
  targetPrice: number
  currentPrice: number
  status: 'active' | 'paused'
  createdAt: string
}

export default function AlertsPage() {
  const [alerts, setAlerts] = useState<Alert[]>([
    { id: 1, product: 'iPhone 15 Pro Max', targetPrice: 999, currentPrice: 1099.99, status: 'active', createdAt: '2024-01-15' },
    { id: 2, product: 'Sony WH-1000XM5', targetPrice: 250, currentPrice: 299.99, status: 'active', createdAt: '2024-01-14' },
    { id: 3, product: 'Samsung Galaxy S24 Ultra', targetPrice: 1100, currentPrice: 1199.99, status: 'paused', createdAt: '2024-01-13' },
  ])

  const [showCreateModal, setShowCreateModal] = useState(false)
  const [showEditModal, setShowEditModal] = useState(false)
  const [editingAlert, setEditingAlert] = useState<Alert | null>(null)
  const [newAlert, setNewAlert] = useState({ product: '', targetPrice: '' })

  const handleCreateAlert = () => {
    if (newAlert.product && newAlert.targetPrice) {
      const alert: Alert = {
        id: Date.now(),
        product: newAlert.product,
        targetPrice: parseFloat(newAlert.targetPrice),
        currentPrice: 0,
        status: 'active',
        createdAt: new Date().toISOString().split('T')[0],
      }
      setAlerts([...alerts, alert])
      setNewAlert({ product: '', targetPrice: '' })
      setShowCreateModal(false)
    }
  }

  const handleEditAlert = () => {
    if (editingAlert) {
      setAlerts(alerts.map(a => a.id === editingAlert.id ? { ...editingAlert, targetPrice: parseFloat(newAlert.targetPrice) } : a))
      setShowEditModal(false)
      setEditingAlert(null)
      setNewAlert({ product: '', targetPrice: '' })
    }
  }

  const handleDeleteAlert = (id: number) => {
    setAlerts(alerts.filter(a => a.id !== id))
  }

  const handleToggleAlert = (id: number) => {
    setAlerts(alerts.map(a => a.id === id ? { ...a, status: a.status === 'active' ? 'paused' : 'active' } : a))
  }

  const openEditModal = (alert: Alert) => {
    setEditingAlert(alert)
    setNewAlert({ product: alert.product, targetPrice: alert.targetPrice.toString() })
    setShowEditModal(true)
  }

  return (
    <div className="min-h-screen bg-white">
      <Navbar />

      <main className="container mx-auto px-4 py-8">
        <div className="flex items-center justify-between mb-8">
          <div>
            <h1 className="text-3xl font-bold text-gray-900 mb-2">Price Alerts</h1>
            <p className="text-gray-600">Manage your price drop notifications</p>
          </div>
          <Button onClick={() => setShowCreateModal(true)}>
            <Plus className="w-4 h-4 mr-2" />
            Create Alert
          </Button>
        </div>

        {alerts.length > 0 ? (
          <Card>
            <CardContent className="p-0">
              <div className="overflow-x-auto">
                <table className="w-full">
                  <thead className="bg-gray-50">
                    <tr>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Product</th>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Target Price</th>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Current Price</th>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Status</th>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Created</th>
                      <th className="px-6 py-3 text-right text-xs font-medium text-gray-500 uppercase tracking-wider">Actions</th>
                    </tr>
                  </thead>
                  <tbody className="bg-white divide-y divide-gray-200">
                    {alerts.map((alert) => (
                      <tr key={alert.id} className="hover:bg-gray-50">
                        <td className="px-6 py-4 whitespace-nowrap">
                          <div className="text-sm font-medium text-gray-900">{alert.product}</div>
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap">
                          <div className="text-sm text-gray-900">${alert.targetPrice.toFixed(2)}</div>
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap">
                          <div className="text-sm text-gray-900">${alert.currentPrice.toFixed(2)}</div>
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap">
                          <span className={`inline-flex px-2 py-1 text-xs font-semibold rounded-full ${
                            alert.status === 'active' ? 'bg-green-100 text-green-700' : 'bg-yellow-100 text-yellow-700'
                          }`}>
                            {alert.status}
                          </span>
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                          {alert.createdAt}
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-right text-sm font-medium">
                          <div className="flex items-center justify-end gap-2">
                            <button
                              onClick={() => handleToggleAlert(alert.id)}
                              className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
                              title={alert.status === 'active' ? 'Pause' : 'Activate'}
                            >
                              {alert.status === 'active' ? <Pause className="w-4 h-4 text-gray-500" /> : <Play className="w-4 h-4 text-gray-500" />}
                            </button>
                            <button
                              onClick={() => openEditModal(alert)}
                              className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
                              title="Edit"
                            >
                              <Edit2 className="w-4 h-4 text-gray-500" />
                            </button>
                            <button
                              onClick={() => handleDeleteAlert(alert.id)}
                              className="p-2 hover:bg-red-50 rounded-lg transition-colors"
                              title="Delete"
                            >
                              <Trash2 className="w-4 h-4 text-red-500" />
                            </button>
                          </div>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </CardContent>
          </Card>
        ) : (
          <EmptyState
            icon="bell"
            title="No price alerts yet"
            description="Set up price alerts to get notified when products drop to your desired price."
            action={{
              label: 'Create First Alert',
              onClick: () => setShowCreateModal(true),
            }}
          />
        )}
      </main>

      <Footer />

      {/* Create Alert Modal */}
      <Modal
        isOpen={showCreateModal}
        onClose={() => setShowCreateModal(false)}
        title="Create Price Alert"
      >
        <div className="space-y-4">
          <Input
            label="Product Name"
            placeholder="Enter product name"
            value={newAlert.product}
            onChange={(e) => setNewAlert({ ...newAlert, product: e.target.value })}
          />
          <Input
            label="Target Price"
            type="number"
            placeholder="Enter target price"
            value={newAlert.targetPrice}
            onChange={(e) => setNewAlert({ ...newAlert, targetPrice: e.target.value })}
          />
          <div className="flex gap-3">
            <Button variant="outline" className="flex-1" onClick={() => setShowCreateModal(false)}>
              Cancel
            </Button>
            <Button className="flex-1" onClick={handleCreateAlert}>
              Create Alert
            </Button>
          </div>
        </div>
      </Modal>

      {/* Edit Alert Modal */}
      <Modal
        isOpen={showEditModal}
        onClose={() => setShowEditModal(false)}
        title="Edit Price Alert"
      >
        <div className="space-y-4">
          <Input
            label="Product Name"
            placeholder="Enter product name"
            value={newAlert.product}
            onChange={(e) => setNewAlert({ ...newAlert, product: e.target.value })}
          />
          <Input
            label="Target Price"
            type="number"
            placeholder="Enter target price"
            value={newAlert.targetPrice}
            onChange={(e) => setNewAlert({ ...newAlert, targetPrice: e.target.value })}
          />
          <div className="flex gap-3">
            <Button variant="outline" className="flex-1" onClick={() => setShowEditModal(false)}>
              Cancel
            </Button>
            <Button className="flex-1" onClick={handleEditAlert}>
              Save Changes
            </Button>
          </div>
        </div>
      </Modal>
    </div>
  )
}
