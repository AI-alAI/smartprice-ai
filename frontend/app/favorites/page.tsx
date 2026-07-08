'use client'

import React, { useState } from 'react'
import { Heart } from 'lucide-react'
import { Navbar } from '@/components/layout/Navbar'
import { Footer } from '@/components/layout/Footer'
import { ProductCard } from '@/components/shared/ProductCard'
import { EmptyState } from '@/components/shared/EmptyState'
import { trendingProducts, featuredDeals } from '@/lib/data'

export default function FavoritesPage() {
  const [favorites, setFavorites] = useState(trendingProducts.slice(0, 4))

  const handleRemoveFavorite = (productId: string) => {
    setFavorites(favorites.filter(p => p.id !== productId))
  }

  return (
    <div className="min-h-screen bg-white">
      <Navbar />

      <main className="container mx-auto px-4 py-8">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">My Favorites</h1>
          <p className="text-gray-600">{favorites.length} products saved</p>
        </div>

        {favorites.length > 0 ? (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
            {favorites.map((product) => (
              <ProductCard
                key={product.id}
                product={product}
                onFavorite={handleRemoveFavorite}
                isFavorite={true}
              />
            ))}
          </div>
        ) : (
          <EmptyState
            icon="heart"
            title="No favorites yet"
            description="Start saving products you love by clicking the heart icon on any product."
            action={{
              label: 'Browse Products',
              onClick: () => (window.location.href = '/search'),
            }}
          />
        )}
      </main>

      <Footer />
    </div>
  )
}
