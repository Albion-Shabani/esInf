# test generali per verificare che tutti vado come previsto

import unittest

import lib.g2d as g2d
from car import Car
from arena import Arena, TOTAL_MAP
from opponent import Opponent
from game import Game, MAX_GIRI


# ---------------------------------------------------------------- AUTO
class TestAuto(unittest.TestCase):

    def setUp(self):
        self.auto = Car((100, 100))

    def test_parte_ferma(self):
        self.assertEqual(self.auto._speed, 0)

    def test_accelera_con_freccia_su(self):
        self.auto.move(["ArrowUp"])
        self.assertGreater(self.auto._speed, 0)

    def test_va_verso_destra(self):
        self.auto.move(["ArrowUp"])
        x, y = self.auto.pos()
        self.assertGreater(x, 100)          
        self.assertEqual(y, 100)            

    def test_non_supera_la_velocita_massima(self):
        for _ in range(100):                
            self.auto.move(["ArrowUp"])
        self.assertEqual(self.auto._speed, 8)

    def test_in_movimento_sterza(self):
        self.auto.move(["ArrowUp", "ArrowRight"])
        self.assertEqual(self.auto._angle, 1)

    def test_respawn_ferma_e_gira_l_auto(self):
        for _ in range(10):
            self.auto.move(["ArrowUp"])
        self.auto.respawn((200, 150), (200, 300))          
        self.assertEqual(self.auto.pos(), (200, 150))
        self.assertEqual(self.auto._speed, 0)
        self.assertEqual(self.auto._angle, 8)              


# ---------------------------------------------------------------- ARENA
class TestArena(unittest.TestCase):

    def setUp(self):
        self.arena = Arena(0)              

    def test_i_checkpoint_sono_stati_letti(self):
        self.assertGreaterEqual(len(self.arena.checkPoint), 3)

    def test_il_checkpoint_e_sulla_strada(self):
        x, y = self.arena.checkPoint[0]
        self.assertTrue(self.arena.is_road((x, y)))

    def test_l_erba_non_e_strada(self):
        self.assertFalse(self.arena.is_road((2, 2)))

    def test_fuori_dallo_schermo_non_e_strada(self):
        self.assertFalse(self.arena.is_road((-5, 100)))

    def test_prendere_il_checkpoint_giusto_fa_avanzare(self):
        self.assertEqual(self.arena.i_checkPoint, 1)
        self.arena.check_checkPoint(self.arena.checkPoint[1])
        self.assertEqual(self.arena.i_checkPoint, 2)

    def test_un_checkpoint_lontano_non_conta(self):
        self.arena.check_checkPoint((0, 0))
        self.assertEqual(self.arena.i_checkPoint, 1)

    def test_giro_completo(self):
        ordine = list(range(1, len(self.arena.checkPoint))) + [0]
        for i in ordine:
            self.arena.check_checkPoint(self.arena.checkPoint[i])
        self.assertEqual(self.arena.giri_totali, 1)


# ---------------------------------------------------------------- AVVERSARIO
class TestAvversario(unittest.TestCase):

    def setUp(self):
        self.punti = Arena(0).checkPoint
        self.avv = Opponent(self.punti)

    def test_parte_dal_primo_punto(self):
        self.assertEqual(self.avv.pos(), self.punti[0])

    def test_si_muove(self):
        for _ in range(20):
            self.avv.move()
        self.assertNotEqual(self.avv.pos(), self.punti[0])

    def test_completa_un_giro(self):
        frame = 0
        while self.avv.giri_totali < 1 and frame < 1000:
            self.avv.move()
            frame += 1
        self.assertEqual(self.avv.giri_totali, 1)


# ---------------------------------------------------------------- MAPPE
class TestMappe(unittest.TestCase):

    def test_checkpoint_di_tutte_le_mappe_su_strada(self):
        for n in range(TOTAL_MAP):
            arena = Arena(n)
            for i, punto in enumerate(arena.checkPoint):
                with self.subTest(mappa=n + 1, checkpoint=i):
                    self.assertTrue(arena.is_road(punto))

    def test_auto_parte_su_strada_in_tutte_le_mappe(self):
        for n in range(TOTAL_MAP):
            arena = Arena(n)
            auto = Car(arena.checkPoint[0])
            with self.subTest(mappa=n + 1):
                self.assertTrue(arena.is_road(auto.center()))


# ---------------------------------------------------------------- GAME
class TestGame(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # serve un canvas per poter chiamare tick()
        g2d.init_canvas((512, 480), 1)

    def setUp(self):
        self._keys_originali = g2d.current_keys
        self.tasti = []
        g2d.current_keys = lambda: list(self.tasti)
        self.game = Game()

    def tearDown(self):
        g2d.current_keys = self._keys_originali

    def _gara_finita(self, tempo_giocatore, tempo_avversario):
        """Porta il gioco in uno stato di gara conclusa."""
        self.game._final_time = tempo_giocatore
        self.game._final_time_opponent = tempo_avversario
        self.game.player_finished = True
        self.game._opponent.giri_totali = self.game.giri   # l'avversario non si muove piu'

    # --- stato iniziale
    def test_stato_iniziale(self):
        self.assertEqual(self.game.giri, MAX_GIRI)
        self.assertFalse(self.game.finished)
        self.assertFalse(self.game.player_finished)
        self.assertIsNone(self.game._final_time)
        self.assertIsNone(self.game._final_time_opponent)

    def test_auto_parte_sul_primo_checkpoint(self):
        self.assertEqual(self.game._car.pos(), self.game._arena.checkPoint[0])
        self.assertEqual(self.game._car._speed, 0)

    # --- bug dei giri che salivano da soli
    def test_non_vinci_stando_fermo(self):
        for _ in range(10):
            self.game.tick()
        self.assertFalse(self.game.player_finished)
        self.assertEqual(self.game._arena.giri_totali, 0)

    # --- vittoria
    def test_winner_se_giocatore_piu_veloce(self):
        self.game._final_time = 20.0
        self.game._final_time_opponent = 30.0
        self.assertTrue(self.game.winner())

    def test_winner_se_avversario_piu_veloce(self):
        self.game._final_time = 40.0
        self.game._final_time_opponent = 30.0
        self.assertFalse(self.game.winner())

    def test_winner_se_avversario_non_ha_finito(self):
        self.game._final_time = 20.0
        self.assertTrue(self.game.winner())

    def test_giocatore_finisce_dopo_tre_giri(self):
        self.game._arena.giri_totali = self.game.giri
        self.game.tick()
        self.assertTrue(self.game.player_finished)
        self.assertIsNotNone(self.game._final_time)

    def test_gara_finita_solo_quando_finiscono_entrambi(self):
        self.game._final_time = 20.0
        self.game.player_finished = True
        self.game.tick()
        self.assertFalse(self.game.finished)          # manca l'avversario
        self.game._final_time_opponent = 30.0
        self.game.tick()
        self.assertTrue(self.game.finished)

    # --- respawn
    def test_auto_fuori_strada_torna_sull_ultimo_checkpoint(self):
        self.game._car._x, self.game._car._y = 2, 2          # sull'erba
        self.game._car._speed = 5
        self.game.tick()
        self.assertEqual(self.game._car.pos(), self.game._arena.checkPoint[0])
        self.assertEqual(self.game._car._speed, 0)

    # --- restart e cambio mappa
    def test_restart_resetta_la_gara_e_tiene_la_mappa(self):
        self.game._map = 2
        self.game.restart()
        self.assertEqual(self.game._map, 2)
        self.assertEqual(self.game._arena.current_map, 2)
        self.assertEqual(self.game._arena.giri_totali, 0)
        self.assertFalse(self.game.finished)

    def test_next_map_passa_alla_mappa_successiva(self):
        self.game.next_map()
        self.assertEqual(self.game._map, 1)
        self.assertEqual(self.game._arena.current_map, 1)

    def test_next_map_ricomincia_dopo_l_ultima(self):
        self.game._map = TOTAL_MAP - 1
        self.game.next_map()
        self.assertEqual(self.game._map, 0)

    def test_spazio_a_gara_finita_riavvia(self):
        self._gara_finita(20.0, 30.0)
        self.game.tick()                                  # aggiorna finished
        self.assertTrue(self.game.finished)
        self.tasti = ["Spacebar"]
        self.game.tick()
        self.assertFalse(self.game.finished)
        self.assertEqual(self.game._map, 0)

    def test_n_a_gara_finita_cambia_mappa(self):
        self._gara_finita(20.0, 30.0)
        self.game.tick()
        self.tasti = ["n"]
        self.game.tick()
        self.assertEqual(self.game._map, 1)
        self.assertFalse(self.game.finished)

    def test_spazio_a_gara_in_corso_non_riavvia(self):
        self.game._arena.giri_totali = 1
        self.tasti = ["Spacebar"]
        self.game.tick()
        self.assertEqual(self.game._arena.giri_totali, 1)

    # --- dimensioni
    def test_dimensioni_finestra(self):
        self.assertEqual(self.game.width(), 512)
        self.assertEqual(self.game.height(), 480)
        self.assertGreater(self.game.scale(), 0)


if __name__ == "__main__":
    unittest.main()