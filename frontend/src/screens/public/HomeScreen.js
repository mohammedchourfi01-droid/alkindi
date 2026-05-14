import React from 'react';
import { ScrollView, Text, View, Button } from 'react-native';
import PrimaryCard from '../../components/PrimaryCard';
import { useTheme } from '../../theme/ThemeProvider';
export default function HomeScreen() {
  const { colors, toggle, mode } = useTheme();
  return <ScrollView style={{ backgroundColor: colors.bg, padding: 16 }}><Text style={{ color: colors.text, fontSize: 28, fontWeight: '800', marginVertical: 16 }}>SoukFlow Marketplace</Text><Button title={`Switch ${mode === 'light' ? 'Dark' : 'Light'} Mode`} onPress={toggle} /><View style={{ marginTop: 16 }}><PrimaryCard title="Curated Moroccan Suppliers" subtitle="Premium B2B/B2C sourcing with secure quotations." /><PrimaryCard title="Instant RFQ" subtitle="Send requests and compare offers in one workflow." /></View></ScrollView>;
}
