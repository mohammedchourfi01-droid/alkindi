import React from 'react';
import { View, Text, StyleSheet } from 'react-native';
import { useTheme } from '../theme/ThemeProvider';
export default function PrimaryCard({ title, subtitle }) {
  const { colors } = useTheme();
  return <View style={[styles.card, { backgroundColor: colors.card }]}><Text style={[styles.title, { color: colors.text }]}>{title}</Text><Text style={{ color: colors.subtext }}>{subtitle}</Text></View>;
}
const styles = StyleSheet.create({ card: { padding: 16, borderRadius: 18, shadowColor: '#000', shadowOpacity: 0.08, shadowRadius: 8, marginBottom: 12 }, title: { fontSize: 16, fontWeight: '700', marginBottom: 6 } });
