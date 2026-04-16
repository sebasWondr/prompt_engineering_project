/**
 * @fileoverview Statistical utility functions for numeric datasets with
 * formatted output support. Follows SOLID principles: each function has a
 * single responsibility, and formatting is decoupled from calculation.
 */

// ---------------------------------------------------------------------------
// Calculation helpers
// ---------------------------------------------------------------------------

/**
 * Computes the sum of all values in an array.
 *
 * @param {number[]} values - A non-empty array of numbers.
 * @returns {number} The sum of the values.
 */
function sum(values) {
  return values.reduce((total, v) => total + v, 0);
}

/**
 * Computes the arithmetic mean of an array of numbers.
 *
 * @param {number[]} values - A non-empty array of numbers.
 * @returns {number} The average value, or 0 if the array is empty.
 */
function average(values) {
  if (values.length === 0) return 0;
  return sum(values) / values.length;
}

/**
 * Returns the largest value in an array.
 *
 * @param {number[]} values - A non-empty array of numbers.
 * @returns {number} The maximum value.
 */
function max(values) {
  return Math.max(...values);
}

/**
 * Returns the smallest value in an array.
 *
 * @param {number[]} values - A non-empty array of numbers.
 * @returns {number} The minimum value.
 */
function min(values) {
  return Math.min(...values);
}

// ---------------------------------------------------------------------------
// Formatting helpers
// ---------------------------------------------------------------------------

/**
 * Formats a number as a US-dollar currency string.
 *
 * @param {number} value - The numeric value to format.
 * @returns {string} A string in the form "$0.00".
 */
function formatCurrency(value) {
  return `$${value.toFixed(2)}`;
}

/**
 * Formats a decimal fraction as a percentage string.
 *
 * @param {number} value - A decimal fraction (e.g. 0.25 for 25 %).
 * @returns {string} A string in the form "25.0%".
 */
function formatPercent(value) {
  return `${(value * 100).toFixed(1)}%`;
}

// ---------------------------------------------------------------------------
// Report
// ---------------------------------------------------------------------------

/**
 * Computes key statistics for a dataset and prints a formatted report.
 *
 * @param {number[]} data - The numeric dataset to analyse.
 */
function printStatisticsReport(data) {
  const stats = {
    sum: sum(data),
    average: average(data),
    max: max(data),
    min: min(data),
  };

  console.log(`Sum     : ${formatCurrency(stats.sum)}`);
  console.log(`Average : ${formatCurrency(stats.average)}`);
  console.log(`Max     : ${formatCurrency(stats.max)}`);
  console.log(`Min     : ${formatCurrency(stats.min)}`);
}

// ---------------------------------------------------------------------------
// Entry point
// ---------------------------------------------------------------------------

printStatisticsReport([10.5, 3.2, 7.8, 22.0, 5.5]);
