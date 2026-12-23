import { describe, expect, it } from 'vitest'
import { render, screen } from '@testing-library/react'
import App from './App'

describe('StudyPlan shell', () => {
  it('renders the application name', () => {
    render(<App />)
    expect(screen.getByRole('heading', { name: 'StudyPlan V2' })).toBeTruthy()
  })
})
