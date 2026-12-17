import random

tales_face = [[6,3,0,7,4,1,8,5,2,
          38,37,36,
          11,10,9,
          20,19,18,
          29,28,27,],

         [11,14,17,10,13,16,9,12,15,
          36,39,42,
          51,52,53,
          26,23,20,
          2,1,0],

         [18,19,20,21,22,23,24,25,26,
          8,5,2,
          9,12,15,
          53,50,47,
          35,32,29],
          
         [27,30,33,28,31,34,29,32,35,
          38,41,44,
          45,46,47,
          24,21,18,
          8,7,6],

         [42,43,44,39,40,41,36,37,38,
          51,48,45,
          33,30,27,
          6,3,0,
          11,14,17],

         [45,48,51,46,49,52,47,50,53,
          44,43,42,
          17,16,15,
          26,25,24,
          35,34,33]]

face_name = {'x+':1, 'x-':3, 'y+':2, 'y-':4, 'z+':0, 'z-':5}

def do_move(datas, norm_move, view, times=1):
    for data in datas:
        for _ in range(times):
            for (a,b) in norm_move:
                a,b = view[a], view[b]
                data[a], data[b] = data[b], data[a] 

class MoveNorm:
    def __init__(self, swaps, inv_move = None):
        self.swaps = swaps

        if inv_move is None:
            self.inv_move = MoveNorm(swaps[::-1], inv_move=self)
        else:
            self.inv_move = inv_move

    def inv(self):
        return self.inv_move

class SequenceMove:
    def __init__(self, moves, inv_seq = None):
            self.moves = moves

            if inv_seq is None:
                self.inv_move = SequenceMove([(m[0].inv(), m[1]) for m in reversed(moves)], inv_seq=self)
            else:
                self.inv_move = inv_seq
    
    def inv(self):
        return self.inv_move

    def perform(self, datas, times=1):
        for (move, view_name) in self.moves:
            do_move(datas, move.swaps, tales_face[face_name[view_name]], times=times)

rotate_face = MoveNorm([(0,6), (6,8), (8,2), #shift front corners
                        (3,7), (7,5), (5,1), #shift front middle pieces
                        (10,19), (19,16), (16,13), #shift lateral middle
                        (9,18), (18,15), (15,12), #shift 1st lateral corner
                        (20,17), (17,14), (14,11), #shift 2st lateral corner
                        ])

rotate_face_o = [(0,6), (6,8), (8,2), #shift front corners
               (3,7), (7,5), (5,1), #shift front middle pieces
               (10,19), (19,16), (16,13), #shift lateral middle
               (9,18), (18,15), (15,12), #shift 1st lateral corner
               (20,17), (17,14), (14,11), #shift 2st lateral corner
               ]

rotate_face_a = [(0,2), (8,2), (6,8), #shift front corners
               (3,1), (5,1), (7,5),  #shift front middle pieces
               (10,13), (16,13), (19,16),  #shift lateral middle
               (9,12), (15,12), (18,15),  #shift 1st lateral corner
               (20,11), (14,11), (17,14),  #shift 2st lateral corner
               ]

swap_corners_0 = [(0,6), (9, 18), (17, 20)]


def shuffle(datas, n_it, list_moves):
    list_views = tales_face
    for _ in range(n_it):
        move, view = random.randrange(len(list_moves)), random.randrange(len(list_views))
        move, view = list_moves[move], list_views[view]
        do_move(datas, move.swaps, view)

def get_solved_cube():
    return (
        ["white"]  * 9 +
        ["blue"]   * 9 +
        ["red"]    * 9 +  
        ["green"]  * 9 + 
        ["orange"] * 9 +
        ["yellow"] * 9    
    )