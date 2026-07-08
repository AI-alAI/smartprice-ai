import api from '@/lib/axios'
import type { Favorite, Alert } from '@/types'

export const favoriteService = {
  async getFavorites(): Promise<Favorite[]> {
    const response = await api.get<Favorite[]>('/favorites')
    return response.data
  },

  async addFavorite(productId: number): Promise<Favorite> {
    const response = await api.post<Favorite>('/favorites', { product_id: productId })
    return response.data
  },

  async removeFavorite(favoriteId: number): Promise<void> {
    await api.delete(`/favorites/${favoriteId}`)
  }
}

export const alertService = {
  async getAlerts(): Promise<Alert[]> {
    const response = await api.get<Alert[]>('/alerts')
    return response.data
  },

  async createAlert(productId: number, targetPrice: number): Promise<Alert> {
    const response = await api.post<Alert>('/alerts', {
      product_id: productId,
      target_price: targetPrice
    })
    return response.data
  },

  async updateAlert(alertId: number, data: { target_price?: number; is_active?: boolean }): Promise<Alert> {
    const response = await api.put<Alert>(`/alerts/${alertId}`, data)
    return response.data
  },

  async deleteAlert(alertId: number): Promise<void> {
    await api.delete(`/alerts/${alertId}`)
  }
}
