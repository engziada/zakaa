import test from 'node:test';
import assert from 'node:assert/strict';
import { currencyFor, countryFrom, withCurrency } from '../src/currency.js';

const html = '<!doctype html>\n<html lang="ar" dir="rtl" data-theme="dark">\n<head></head></html>';

function assetResponse(body = html, type = 'text/html; charset=utf-8', status = 200) {
  return new Response(body, { status, headers: { 'content-type': type } });
}

test('Egypt is the pound and every other country, including an unknown one, is the dollar', () => {
  assert.equal(currencyFor('EG'), 'EGP');
  for (const country of ['US', 'SA', 'AE', 'GB', 'DE', null, undefined, '']) {
    assert.equal(currencyFor(country), 'USD', String(country));
  }
});

test('the country comes from Cloudflare and an unreadable one is null', () => {
  assert.equal(countryFrom({ cf: { country: 'EG' } }), 'EG');
  assert.equal(countryFrom({ cf: { country: 'US' } }), 'US');
  for (const request of [{}, { cf: {} }, { cf: { country: 'XX' } }, { cf: { country: 'eg' } }, { cf: null }]) {
    assert.equal(countryFrom(request), null, JSON.stringify(request));
  }
});

test('an Egyptian page leaves the edge with the pound already on <html>', async () => {
  const out = await withCurrency(assetResponse(), 'EG');
  const body = await out.text();
  assert.match(body, /<html data-currency="EGP" lang="ar"/);
  assert.equal(out.headers.get('vary'), 'CF-IPCountry');
});

test('an unknown country leaves the edge with the dollar already on <html>', async () => {
  const body = await (await withCurrency(assetResponse(), null)).text();
  assert.match(body, /<html data-currency="USD" lang="ar"/);
});

test('the attribute is written once and nothing else is touched', async () => {
  const first = await (await withCurrency(assetResponse(), 'EG')).text();
  const second = await (await withCurrency(assetResponse(first), 'EG')).text();
  assert.equal(first, second);
  assert.equal(first.match(/data-currency=/g).length, 1);
});

test('only HTML responses are rewritten', async () => {
  const css = await withCurrency(assetResponse('body{}', 'text/css'), 'EG');
  assert.equal(await css.text(), 'body{}');
  const missing = await withCurrency(assetResponse('', 'text/html', 404), 'EG');
  assert.equal(await missing.text(), '');
});
