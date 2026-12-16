"""Check the tarot extensions with synthetic input only."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'skills'
sys.path[:0] = [str(ROOT/skill/'scripts') for skill in
                ('draw-tarot','lookup-tarot-cards','map-tarot-spreads')]
from card import lookup
from layout import plans
from reading import deal
from tarot import DECK


class TarotSuite(unittest.TestCase):
    def test_all_cards(self):
        for i, name in enumerate(DECK, 1):
            self.assertEqual(lookup(name)['id'], i)
            self.assertEqual(lookup(-i)['ko'], name)
            for field in ('image','upright','reversed'):
                self.assertTrue(lookup(i)[field])
        self.assertEqual(lookup('힘')['rws_number'], 8)
        self.assertEqual(lookup('정의')['rws_number'], 11)

    def test_positions(self):
        for key in list(plans)+[str(n) for n in range(1,79)]:
            sign=2 if key in ('waite','waite42') else None
            out=deal(key,reverse=True,sign=sign)
            record=[p['id'] for p in out['positions']]
            n=len(record)
            if key.isdecimal():
                self.assertEqual(n,int(key))
            self.assertNotIn(sign,list(map(abs,record)))
            self.assertEqual(len(set(map(abs,record))),n)
            self.assertEqual(sorted(out['read_order']),list(range(1,n+1)))
            self.assertEqual(out['positions'],deal(key,replay=record,sign=sign)['positions'])

    def test_roles(self):
        record=[42,17,18]
        for key,order,role in [('time',[1,2,3],'현재'),('bond',[1,3,2],'관계')]:
            out=deal(key,replay=record)
            self.assertEqual(out['read_order'],order)
            self.assertEqual(out['positions'][1]['role'],role)
        self.assertEqual(deal('waite',sign=2)['positions'][2]['role'],'목표')
        self.assertEqual(deal('modern')['positions'][2]['role'],'기반')
        self.assertEqual(deal('waite42',sign=3)['positions'][-1]['x'],0)

    def test_limits(self):
        for key in ('0','79','unknown','waite'):
            with self.assertRaises(ValueError):
                deal(key)
        for replay in ([1,2],[1,-1,3],[0,2,3],[1,2,79]):
            with self.assertRaises(ValueError):
                deal('time',replay=replay)
        for pair in [(0,1),(2,3),(1,0)]:
            with self.assertRaises(ValueError):
                deal('time',clarify=pair)
        with self.assertRaises(ValueError):
            deal('78',clarify=(1,1))
        out=deal('time',replay=[1,-2,3],clarify=(2,2))
        self.assertEqual(len({1,2,3}|{abs(p['id']) for p in out['new_clarifiers']}),5)

if __name__=='__main__':
    unittest.main()
