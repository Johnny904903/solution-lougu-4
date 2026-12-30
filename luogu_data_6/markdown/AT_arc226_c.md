# AT_arc226_c [ARC226C] Square Corner Packing

- 难度：省选/NOI−（difficulty=6）
- 标签：递推, 构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc226_c

## 题目描述

有一个 $H$ 行 $W$ 列的网格。记 $(i, j)$ 为从上往下第 $i$ 行、从左往右第 $j$ 列的单元格。初始时，所有单元格都是白色。

你可以执行如下操作任意次：

- 选择满足如下条件的整数 $r, c, s$，并将单元格 $(r, c), (r+s, c), (r, c+s), (r+s, c+s)$ 涂成黑色。
    - $1 \le r < r+s \le H$
    - $1 \le c < c+s \le W$
    - 单元格 $(r, c), (r+s, c), (r, c+s), (r+s, c+s)$ 都是白色。

请你求出最多可以执行多少次操作，并输出一种达到最大操作次数的操作序列。

共有 $T$ 组测试数据。请分别解答每一组数据。

## 输入格式

输入由标准输入给出，格式如下：

> $T$  
> $\text{case}_1$  
> $\text{case}_2$  
> $\vdots$  
> $\text{case}_T$

每组测试数据包含一行：

> $H$ $W$

## 输出格式

对于每组测试数据，设最多可以执行 $K$ 次操作，每次操作选择的整数为 $r_i, c_i, s_i$，请输出如下格式：

> $K$  
> $r_1$ $c_1$ $s_1$  
> $r_2$ $c_2$ $s_2$  
> $\vdots$  
> $r_K$ $c_K$ $s_K$

如果存在多种达到最大操作次数的方案，输出任意一种均可。

## 样例

### 样例输入 #1

```text
2
5 6
2 2
```

### 样例输出 #1

```text
6
1 1 3
3 4 2
1 2 3
3 3 2
1 3 3
2 1 1
1
1 1 1
```

## 提示

### 样例解释 1

对于第一组测试数据，输出的 6 次操作分别将如下单元格染成黑色。数字 $i$ 表示在第 $i$ 次操作中被染黑的单元格，`.` 表示从未被染黑的单元格。

```
135135
66....
664242
135135
..4242
```

其他输出方案只要满足条件也可通过。

### 数据范围

- $1 \le T \le 500$
- $2 \le H, W \le 500$
- 所有测试数据中 $HW$ 的总和不超过 $250000$。
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：题解：AT_arc226_c [ARC226C] Square Corner Packing

- 作者：P2441M（UID 1063026）
- 发布时间：2026-08-10 12:46
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/ov0xvfpy

有意思题。激战一个小时做出来了。

尝试分析操作次数的上界，不妨转化成剩余白色格子数量 $c$ 的下界。

显然要有 $c\equiv nm\pmod{4}$。

观察到每次操作，每行减少的白色格子数量为 $0/2$，因此若 $m$ 为奇数，则 $c\geq n$。同理，若 $n$ 为奇数，则 $c\geq m$。

容易发现 $n,m$ 中至少有一个是偶数的情况是平凡的，用 $2\times 2$ 尽量铺满即可。

下面考虑 $n,m$ 都是奇数怎么做。我们希望留下恰好 $\max(n,m)$ 个白色格子。

不妨先考虑 $5\times 5$ 怎么做。手玩可以得到这样的构造：

![C44SBbS.md.png](https://iili.io/C44SBbS.md.png)

先把四个角涂黑，再风车状地做 $4$ 次 $2\times 2$。

这样恰好留下来了 $5$ 个白色格子，恰好贴紧下界。

进一步地，我们发现这个构造可以递归。具体来说，对于 $n\equiv 1\pmod{4}$，我们可以用和 $5\times 5$ 相似的构造来处理外围的宽度为 $2$ 的边框，再递归到 $n-4$ 的子问题。

例如，对于 $9\times 9$ 的正方形，我们这样填：

![C44L7ku.md.png](https://iili.io/C44L7ku.md.png)

不难证明这样的递归构造恰好会留下 $n$ 个白色格子。

对于 $n\equiv 3\pmod{4}$ 的情况，我们先用递归构造填满左上角的 $(n-2)\times (n-2)$ 的正方形，再用 $2\times 2$ 去铺下边和右边。此时下边和右边会空出来 $2$ 个白色格子，加起来恰好留下 $n$ 个白色格子。

现在回到原来的问题，不妨设 $n\leq m$。我们先铺 $n\times n$ 的正方形，这里会留下 $n$ 个白色格子。此时右边剩下 $n\times (m-n)$ 的矩形，$m-n$ 是偶数，直接铺就好了。这样右边又会留下 $m-n$ 个白色格子，加起来恰好留下 $m$ 个。$n>m$ 同理。

时间复杂度 $\mathcal{O}(nm)$。

:::success[代码]

```cpp
#include <bits/stdc++.h>

using namespace std;

using ll = long long;
using i128 = __int128;
using ui = unsigned int;
using ull = unsigned long long;
using u128 = unsigned __int128;
using ld = long double;
using pii = pair<int, int>;
const int MAXN = 505;

template<typename T> T lowbit(T x) { return x & -x; }
template<typename T> void chkMin(T &x, T y) { x = y < x ? y : x; }
template<typename T> void chkMax(T &x, T y) { x = x < y ? y : x; }
constexpr int lg2(ll x) { return 63 ^ __builtin_clzll(x); }
constexpr ll bitCeil(ll x) { return x == 1 ? 1ll : 1ll << lg2(x - 1) + 1; }

int tc, n, m;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	
	cin >> tc;
	while (tc--) {
		cin >> n >> m;

		if ((~n & 1) || (~m & 1)) {
			int x = 0;
			if ((~n & 1) && (m & 1)) x = n;
			else if ((~m & 1) && (n & 1)) x = m;
			cout << (n * m - x >> 2) << '\n';
			for (int i = 1; i < n; i += 2) {
				for (int j = 1; j < m; j += 2) {
					cout << i << ' ' << j << ' ' << 1 << '\n';
				}
			}
		} else {
			auto [mn, mx] = minmax({n, m});
			cout << (n * m - mx >> 2) << '\n';

			auto square1 = [&](auto &&self, int n, int x, int y) -> void {
				if (n == 1) return;
				cout << x << ' ' << y << ' ' << n - 1 << '\n';
				for (int i = 1; i < n - 2; i += 2) cout << x << ' ' << y + i << ' ' << 1 << '\n';
				for (int i = 1; i < n - 2; i += 2) cout << x + i << ' ' << y + n - 2 << ' ' << 1 << '\n';
				for (int i = n - 3; i > 1; i -= 2) cout << x + n - 2 << ' ' << y + i << ' ' << 1 << '\n';
				for (int i = n - 3; i > 1; i -= 2) cout << x + i << ' ' << y << ' ' << 1 << '\n';
				self(self, n - 4, x + 2, y + 2);
			};

			auto square3 = [&](int n, int x, int y) {
				square1(square1, n - 2, x, y);
				for (int i = 1; i < n; i += 2) cout << i << ' ' << n - 1 << ' ' << 1 << '\n';
				for (int i = 1; i < n - 2; i += 2) cout << n - 1 << ' ' << i << ' ' << 1 << '\n';	
			};

			if (mn % 4 == 1) square1(square1, mn, 1, 1);
			else square3(mn, 1, 1);

			if (n < m) {
				for (int i = 1; i < n; i += 2) {
					for (int j = n + 1; j < m; j += 2) {
						cout << i << ' ' << j << ' ' << 1 << '\n';
					}
				}
			} else {
				for (int i = m + 1; i < n; i += 2) {
					for (int j = 1; j < m; j += 2) {
						cout << i << ' ' << j << ' ' << 1 << '\n';
					}
				}
			}
		}
	}
	return 0;
}
```

:::

---

### 题解 2：arc226_c

- 作者：IntoTheDusk（UID 784829）
- 发布时间：2026-08-09 22:18
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/fwuk5f4r

难绷题。赛中最后 5min 绝杀！

注意到我们可以选择 $(r,c,1)$ 使得一个 $2 \times 2$ 的方格被填满。下文称这一种结构为“方格”。

有一个很显然的下界是 $\lfloor\frac{n}{2}\rfloor \times \lfloor\frac{m}{2}\rfloor$。我们只要尽量用方格去贪心的匹配即可。我们称这一种构造是“平凡的构造”。

通过打表，我们发现，当 $n,m \equiv 1 \pmod{2}$ 的时候平凡的构造是错的，其余情况都是对的。于是我们考虑怎么做 $n,m \equiv 1 \pmod{2}$。

不妨假设 $n\le m$。$m >n$ 的情况颠倒一下即可。

首先，我们可以将最右侧那一段 $n \times m-n$ 的矩形用平凡的构造填满。于是，接下来我们只需要在乎左侧 $n \times n$ 的正方形。

我们可以采用递归的构造。假设我们想要对一个 $L \times L$ 的矩形开展构造（其中 $L$ 为奇数），则我们可以按照下列步骤：

- 将矩形的四个角填满，也就是 $(1,1,L-1)$。
- 将矩形的一周用方格填满。具体地，对于 $1 \sim \frac{L-3}{2}$ 之间的每一个正整数，我们选择 $(1,2i,1),(2i,L-1,1),(L-1,L-2i,1),(L-2i,1,1)$。
- 最后中央剩下一个 $(L-4) \times (L-4)$ 的正方形，递归即可。

可能有点抽象，下面以 $L=7$ 为例。

![](https://cdn.luogu.com.cn/upload/image_hosting/re3l36q1.png)

上图中，红色的方格就是第一次操作填的，其他非白颜色的方格就是绕着周边填，画斜线的部分就是递归的部分。

这种构造的答案是 $\lfloor\frac{n}{2}\rfloor \times \lfloor\frac{m}{2}\rfloor+\lfloor\frac{\min(n,m)-1}{4}\rfloor$。可以证明，这就是最优的。

于是就做完了。时间复杂度 $\mathcal{O}\left(Tnm\right)$。

[评测记录。](https://atcoder.jp/contests/arc226/submissions/78262606)

---

### 题解 3：ARC226C

- 作者：wosile（UID 280243）
- 发布时间：2026-08-09 22:32
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/vukfw0h7

气死我了。

显然，每行每列一定有偶数个格子染黑。不难发现只有 $H,W$ 均为奇数的情况是困难的，此时操作次数有上界 $\lfloor \frac{HW-\max(H,W)}{4}\rfloor$。

下面我们通过构造说明这个上界是可以达到的。

对于 $H \neq W$，可以简单地将较大的一个减去 $2$ 并填入 $2 \times 2$ 的小正方形，容易证明不会影响答案。

对于 $H=W=4k+3$，由于留空的格子数至少为 $H+2$，可以通过在 $(H-2,W-2)$ 的构造上额外填入 $2 \times 2$ 的小正方形得到解。

对于 $H=W=5$，我们可以给出构造：

```text
10221
33220
33044
05544
15501
```

考虑增量构造。尝试往右下增加四行四列。形如：

```text
xxxxxeeff
xxxxxeeff
xxxxxgghh
xxxxxgghh
xxxxx0000
aabb00000
aabb00000
ccdd00000
ccdd00000
```

我们只需要找出一个填入标 `0` 位置的方案（至多空四个位置），就能构造出一个多四行四列的解。然而很遗憾这样的解不存在。

考虑增加八行八列。即尝试构造一个填入如下形状的解：

```text
x00000000
000000000
000000000
000000000
000000000
000000000
000000000
000000000
000000000
```

发动技能，**注意到**，以下是一组合法的解：

```text
011223434
511225606
770883434
779880696
abcabcdd0
effe0gddg
5ff0h5hii
abcabc0ii
e09ehgh9g
```

做完了。

什么，居然可以往四周加一圈来增量构造？？？

```cpp
#include<bits/stdc++.h>
using namespace std;
int a[505][505];
vector<array<int,3> >v8;
/*
011223434
511225606
770883434
779880696
abcabcdd0
effe0gddg
5ff0h5hii
abcabc0ii
e09ehgh9g
*/
#define pb push_back
void f(int x,int y,char c){
    assert(!a[x][y]);
    a[x][y]=c;
}
int main(){
    v8.push_back({0,1,1});
    v8.push_back({0,3,1});
    v8.push_back({0,5,2});
    v8.push_back({0,6,2});
    v8.push_back({1,0,5});
    v8.push_back({1,6,2});
    v8.push_back({2,0,1});
    v8.push_back({2,3,1});
    v8.push_back({3,2,5});
    v8.push_back({4,0,3});
    v8.push_back({4,1,3});
    v8.push_back({4,2,3});
    v8.push_back({4,6,1});
    v8.push_back({5,0,3});
    v8.push_back({5,1,1});
    v8.push_back({5,5,3});
    v8.push_back({6,4,2});
    v8.push_back({6,7,1});
    int Tc;
    scanf("%d",&Tc);
    while(Tc--){
        int h,w;
        scanf("%d%d",&h,&w);
        int H=h,W=w;
        for(int i=1;i<=h;i++)for(int j=1;j<=w;j++)a[i][j]=0;
        vector<array<int,3> >vec;
        if(h%2==0 || w%2==0){
            printf("%d\n",(h/2)*(w/2));
            for(int i=1;i<h;i+=2)for(int j=1;j<w;j+=2)vec.pb({i,j,1});
            // cerr<<vec.size()<<endl;
        }
        else{
            printf("%d\n",(h*w-max(h,w))/4);
            while(h>w){
                for(int i=1;i<w;i+=2)vec.pb({h-1,i,1});
                h-=2;
            }
            while(w>h){
                for(int i=1;i<h;i+=2)vec.pb({i,w-1,1});
                w-=2;
            }
            if(h%4==3){
                for(int i=1;i<w;i+=2)vec.pb({h-1,i,1});
                h-=2;
                for(int i=1;i<h;i+=2)vec.pb({i,w-1,1});
                w-=2;
            }
            while(h>=9){
                for(int i=1;i<=h-9;i+=2){
                    for(int j=0;j<4;j++)vec.pb({h-1-j*2,i,1});
                    for(int j=0;j<4;j++)vec.pb({i,h-1-j*2,1});
                }
                for(auto [x,y,z]:v8)vec.pb({h-8+x,h-8+y,z});
                h-=8;
            }
            if(h==5){
                vec.pb({1,1,4});
                vec.pb({1,2,1});
                vec.pb({3,1,1});
                vec.pb({2,4,1});
                vec.pb({4,3,1});
                // printf("1 1 4\n");
                // printf("1 2 1\n");
                // printf("3 1 1\n");
                // printf("2 4 1\n");
                // printf("4 3 1\n");
            }
        }
        for(auto [x,y,z]:vec)printf("%d %d %d\n",x,y,z);
        for(auto [x,y,z]:vec){
            f(x,y,1),f(x+z,y,1),f(x,y+z,1),f(x+z,y+z,1);
        }
        for(int i=1;i<=H;i++){
            for(int j=1;j<=W;j++)printf("%d",a[i][j]);
            printf("\n");
        }
    }
    return 0;
}

```

---

### 题解 4：题解：AT_arc226_c [ARC226C] Square Corner Packing

- 作者：ZnPdCo（UID 560700）
- 发布时间：2026-08-10 08:17
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/zjhzppvd

设 $U$ 表示未被染黑的格子个数。我们的目标变成了最小化 $U$。

因为总共操作 $K$ 次，而每次恰好染黑四个格子，于是 $U=HW-4K$，于是 $U\equiv HW\pmod 4$。

设 $u_i$ 表示第 $i$ 行未被染黑的格子个数，$v_j$ 表示第 $j$ 列未被染黑的格子个数。

那么容易发现，每次操作对任意一行、一列染黑的格子数为 $0$ 或 $2$。即 $u_i,v_j$ 每次操作后奇偶性不变：
$$
u_i\equiv W\pmod 2,\\
v_j\equiv H\pmod 2.
$$
未染色总数满足 $U=\sum_{i=1}^H u_i=\sum_{j=1}^W v_j$。

接下来我们想要达到最优解，思路是导出 $U$ 的理论下界，并构造方案使得其恰好为理论下界。

### $H,W$ 均为偶数

此时直接构造 $(H/2)\times(W/2)$ 个 $2\times 2$ 的正方形即可，$U=0$。

### $H$ 为偶数，$W$ 为奇数（$H$ 为奇数，$W$ 为偶数同理）

我们令 $W\gets W-1$，用 $H,W$ 均为偶数的方法构造，然后最后会剩下一列，这一列我们直接留白，于是 $U=H$。

而由于 $u_i\equiv W\pmod 2$，$W$ 又是奇数，那么 $u_i\equiv 1\pmod 2$，即 $u_i\ge 1$。

那么 $U=\sum_{i=1}^H u_i\ge \sum_{i=1}^H 1=H$。

### $H,W$ 均为奇数，$H=W$

当 $H$ 和 $W$ 为 $1$ 或 $3$ 时，构造是显然的，否则当 $H\ge 5$ 时，我们可以用下面这个方法去递归构造：

```plain
maabbcc.m
.aabbccdd
ll?????dd
ll?????ee
kk?????ee
kk?????ff
jj?????ff
jjiihhgg.
m.iihhggm
```

此时问题的规模减小 $4$，递归下去即可。

- 当 $H\equiv 1\pmod 4$ 时，$U=H$（每次 $H$ 减小 $4$，留白格子数恰好多 $4$，最后 $H=1$，且会剩下一个单独的格子）。
- 当 $H\equiv 3\pmod 4$ 时，$U=H+2$（最后 $H=3$，且会剩下 $3^2-2^2=5$ 个格子）。

接下来导出理论下界。类似地有 $U=\sum_{i=1}^H u_i\ge \sum_{i=1}^H 1=H$。

而由于 $U\equiv HW\pmod 4$，当 $H$ 为奇数时，$H^2$（即 $HW$）模 $4$ 余 $1$。

- 当 $H\equiv 1\pmod 4$ 时，此时 $H$ 模 $4$ 也余 $1$，符合条件，那么 $U\ge H$。
- 当 $H\equiv 3\pmod 4$ 时，此时 $H$ 模 $4$ 余 $3$，不符合条件，最小的符合条件的数应该是 $H+2$，于是 $U\ge H+2$。

### $H,W$ 均为奇数，$H<W$（$H>W$ 同理）

左侧按照 $H=W$ 构造之后，剩下的部分直接用 $2\times 2$ 的正方形填充。那么：

- 当 $H\equiv 1\pmod 4$ 时，$U=H+(W-H)=W$。
- 当 $H\equiv 3\pmod 4$ 时，$U=H+2+(W-H)=W+2$。

接下来导出理论下界。类似地有 $U=\sum_{j=1}^W v_j\ge \sum_{j=1}^W 1=W$。

- 当 $H\equiv 1\pmod 4$ 时，显然有 $W\equiv 1\times W\pmod 4$，符合条件，那么 $U\ge W$。
- 当 $H\equiv 3\pmod 4$ 时，显然有 $2\equiv 2W\pmod 4$，那么 $W+2\equiv 3\times W\pmod 4$，于是最小的符合条件的数应该是 $W+2$，于是 $U\ge W+2$。

---

### 题解 5：题解：AT_arc226_c [ARC226C] Square Corner Packing

- 作者：FHQ_Treap（UID 1120828）
- 发布时间：2026-11-06 08:13
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5db8eqby

> 思维好题！
### 思路
考虑构造一个紧的上界。

分析一下：
- 每次操作，会改变两行，每行均改变两格。
- 也就是说任意一行的最终黑格数量一定是偶数。

令 $K$ 表示最终操作次数，那么容易得到：
$$
K \le \left\lfloor\frac{H}{2}\right\rfloor \times \left\lfloor\frac{W}{2}\right\rfloor
$$
但是这个上界在 $H,W$ 均为奇数的时候是小的，因为最优构造不一定是整整齐齐地进行排列，不妨放宽上界：
- 根据行来看，可得：
  $$
  K \le \left\lfloor\frac{H \times \left\lfloor\frac{W}{2}\right\rfloor}{2}\right\rfloor
  $$
- 根据列来看，可得：
  $$
  K \le \left\lfloor\frac{W \times \left\lfloor\frac{H}{2}\right\rfloor}{2}\right\rfloor
  $$
- 所以：
  $$
  K \le \min\left(\left\lfloor\frac{H \times \left\lfloor\frac{W}{2}\right\rfloor}{2}\right\rfloor,\left\lfloor\frac{W \times \left\lfloor\frac{H}{2}\right\rfloor}{2}\right\rfloor\right)
  $$
容易发现这是一个紧的上界（可以对拍验证）。

---
接下来问题就是如何构造，之前我们知道在 $H,W$ 不全为奇数的时候，一开始的错误上界是对且紧的，所以可以直接整齐排列。

难点在于 $H,W$ 全为奇数的时候如何构造能达到上界的解。
> 之后如果没有特殊说明，将用 $(r,c,s)$ 表示一次题目操作，其中 $r,c,s$ 为任意参数。

考虑手玩 $H = 5,W = 5$ 的最优解，可以得到这样一个矩阵：
```
122.1
.2233
55.33
5544.
1.441
```
> 其中 `.` 表示白色，数字表示黑色，不同数字表示不同的操作编号。

很容易发现，这是一个螺旋结构加上操作一次最大矩阵的结果，虽然这个矩阵比较小，但是我们依然可以看出来它是一个递归结构。

具体地，我们这么操作（这里假设 $H \le W$）：
- 对于当前递归到的矩阵起始下标 $(x,y)$，且当前递归到的方阵大小为 $n \times n$，执行：
  - 如果 $n = 1$，终止。
  - 先执行 $(x,y,n-1)$。
  - 如果 $n = 3$，终止。
  - 然后构造第一种偏移量 $S = \{1,3,\dots,n-4\}$，对于所有 $k \in S$，执行 $(x,y+k,1)$ 和 $(x+k,y+n-2,1)$。
  - 最后构造第二种偏移量 $F = \{2,4,\dots,n-3\}$，对于所有 $k \in F$，执行 $(x+n-2,y+k,1)$ 和 $(x+k,y)$。
  - 令 $n' \to n-4,x' \to x+2,y' \to y+2$，递归 $(n',x',y')$，注意这里不是题目操作。
- 初始时递归 $(\min(H,W),1,1)$，注意这里也不是题目操作。
- 递归完后对于 $i \in [h+1,w],j \in [1,h]$ 的 $(i,j)$ 是没有进行填充的，考虑使用循环填充即可。

容易发现这是对的。
> 最后在 $H>W$ 的时候，可以交换 $H,W$，并且对最终答案做转置操作，即交换 $r,c$。
:::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
vector<tuple<int,int,int>>v;
void f(int n,int x,int y)
{
    if(n == 1)
    {
        return;
    }
    v.push_back({x,y,n-1});
    if(n == 3)
    {
        return;
    }
    int s = n-4,w = n-2,ss = n-3;
    for(int i = 1;i<=s;i+=2)
    {
        int r = x,c = y+i,r1 = x+i,c1 = y+w;
        v.push_back({r,c,1});
        v.push_back({r1,c1,1});
    }
    for(int i = 2;i<=ss;i+=2)
    {
        int r = x+w,c = y+i,r1 = x+i,c1 = y;
        v.push_back({r,c,1});
        v.push_back({r1,c1,1});
    }
    f(s,x+2,y+2);
}
int main()
{
    ios_base::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    int _;
    cin >> _;
    for(int __ = 1;__<=_;++__)
    {
        int h,w;
        cin >> h >> w;
        int ans = min(h*(w>>1)>>1,w*(h>>1)>>1);
        cout << ans << '\n';
        if(h&1&&w&1)
        {
            bool flag = 0;
            if(h>w)
            {
                flag = 1;
                swap(h,w);
            }
            v.clear();
            v.reserve(ans);
            f(h,1,1);
            for(int i = h+1;i<w;i+=2)
            {
                for(int j = 1;j<h;j+=2)
                {
                    v.push_back({j,i,1});
                }
            }
            for(auto [x,y,z]:v)
            {
                if(flag)
                {
                    swap(x,y);
                }
                cout << x << ' ' << y << ' ' << z << '\n';
            }
        }
        else
        {
            for(int i = 1;i<h;i+=2)
            {
                for(int j = 1;j<w;j+=2)
                {
                    cout << i << ' ' << j << " 1\n";
                }
            }
        }
    }
    return 0;
}
```
:::
### 总结
这种类型的构造题可以首先尝试构造一个紧的上界，然后手玩样例发现规律进行上界构造。
### 尾声
如果你也想让这篇题解被更多萌新看到，请你点一个小小的赞，助力我的文章造福更多萌新，谢谢你们！

---

### 题解 6：ARC226C

- 作者：Register_int（UID 406941）
- 发布时间：2026-08-09 22:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/plncmnt2

先算操作的下界。抛开正方形限制不谈，操作形如选两行各删两个点，也是选两列各删两个点。所以 $n\times m$ 长方形操作数上界应该是

$$\min\left(\left\lfloor\frac{n\lfloor m/2\rfloor}2\right\rfloor,\left\lfloor\frac{m\lfloor n/2\rfloor}2\right\rfloor\right)$$

你发现 $n,m$ 至少有一个是偶数的时候就做完了，因为我们可以往里面塞满 $2\times2$ 的正方形。下面只考虑 $n,m$ 均为奇数。

先尝试提出 $5\times 5$ 的一个非平凡构造。

![](https://cdn.luogu.com.cn/upload/image_hosting/e0b0f9kt.png)

容易发现这个构造是可以拓展到任意 $n\times n,n\bmod4=1$ 的：

![](https://cdn.luogu.com.cn/upload/image_hosting/q66i2dl5.png)

而 $n\bmod4=3$ 只需要用 $2\times 2$ 填上边界即可：

![](https://cdn.luogu.com.cn/upload/image_hosting/cp1kmmic.png)

对于 $n\times m$，不妨设 $n\le m$，则可以先构造 $n\times n$ 的情况，再填上剩下 $n\times (m-n)$ 的部分：

![](https://cdn.luogu.com.cn/upload/image_hosting/l1m1powe.png)

这样就达到了理论上界。于是本题解决。

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

int T, n, m; 

int main() {
	for (scanf("%d", &T); T--; ) {
		scanf("%d%d", &n, &m);
		if ((~n & 1) || (~m & 1)) {
			printf("%d\n", (n >> 1) * (m >> 1));
			for (int i = 1; i < n; i += 2) {
				for (int j = 1; j < m; j += 2) printf("%d %d %d\n", i, j, 1);
			}
		} else {
			vector<tuple<int, int, int>> ans;
			int k = min(n, m); bool fl = k % 4 == 3;
			if (fl) k -= 2; 
			if (k > 1) {
				for (int _ = 1; _ < k / 2; _ += 2) {
					int len = k - (_ - 1) * 2;
					ans.emplace_back(_, _, len - 1);
					for (int i = 1; i < len - 2; i += 2) {
						ans.emplace_back(_, _ + i, 1);
						ans.emplace_back(_ + i, _ + len - 2, 1);
						ans.emplace_back(_ + len - 2, _ + len - 2 - i, 1);
						ans.emplace_back(_ + len - 2 - i, _, 1);
					}
				} 
			}
			if (fl) {
				for (int i = 1; i < k; i += 2) ans.emplace_back(i, k + 1, 1);
				for (int i = 1; i <= k; i += 2) ans.emplace_back(k + 1, i, 1);
				k += 2;
			}
			if (n < m) {
				for (int i = 1; i < n - 1; i += 2) {
					for (int j = k + 1; j < m; j += 2) ans.emplace_back(i, j, 1);
				}
			} else {
				for (int i = k + 1; i < n; i += 2) {
					for (int j = 1; j < m - 1; j += 2) ans.emplace_back(i, j, 1);
				}
			}
			printf("%u\n", ans.size());
			for (auto [r, c, s] : ans) printf("%d %d %d\n", r, c, s);
		}
	}
}
```

---

### 题解 7：题解：AT_arc226_c [ARC226C] Square Corner Packing

- 作者：沉石鱼惊旋（UID 516346）
- 发布时间：2026-08-10 12:02
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/q8598ti7

分析一些东西：一次操作会导致某些行某些列多 $2$ 个黑色格子，那么也就是任意时刻一行一列黑点个数都是偶数。

$n,m$ 都是偶数的情况，显然 $\frac{nm}{4}$ 就是直接构造出来的上界。放若干个 $2\times 2$ 即可。

$n,m$ 存在一个偶数，不妨设 $n$ 是奇数，那么显然因为每一列都只能有偶数个黑点，所以每一列都会至少有一个白点，那么上界就是 $\frac{nm-m}{4}$。而这个也是可以构造达到的，就是直接当 $(n-1,m)$ 的情况做 $n,m$ 都是偶数的构造。

若 $n,m$ 都是奇数，参考类似的分析，每一列都会至少有一个白点，每一行都会至少有一个白点，所以上界是 $\lfloor\frac{nm-\max\{n,m\}}{4}\rfloor$，这个也是可以达到的。

首先我们考虑 $n=m$ 且都是奇数的 case，给这个做一个构造。通过手玩不难得到如下的 $5\times 5$ 和 $9\times 9$ 的解：

```none
122.1
.2233
44.33
4455.
1.551

1223344.1
.22334455
aa.....55
aa.....dd
cc.....dd
cc.....bb
99.....bb
99887766.
1.8877661
```

那么也就是 $(4k+1)\times (4k+1)$ 类型可以做到 $\lfloor\frac{nm-\max\{n,m\}}{4}\rfloor$。

对于 $7\times 7$，即为 $(4k+3)\times (4k+3)$ 的类型很遗憾我们只能得到这样一个解：

```none
12233.1
.223344
880.044
88...99
770.099
776655.
1.66551
```

我们浪费了 $\max\{n,m\}+2$ 个格子。也就是我们只能构造 $\lfloor\frac{(4k+3)^2-(4k+3)}{4}\rfloor-2$ 个。不过由于下取整，我们发现上式的分子部分等于 $16k^2+20k+4$，如果不浪费这两个只能构造到 $16k^2+20k+6$，很显然 $\lfloor\frac{16k^2+20k+4}{4}\rfloor=\lfloor\frac{16k^2+20k+6}{4}\rfloor$，也就是我们这样构造操作数依然是上界。

那么所有的 $(2k+1)\times (2k+1)$ 类型就解决了。

不妨设 $n\gt m$，声称如此构造 $m\times m$ 的一个解然后构造一个 $(n-m)\times m$ 的解（注意到 $n-m$ 一定是偶数所以上界是 $\lfloor\frac{(n-m)m-(n-m)}{4}\rfloor$），依然是操作数上界 $(nm-\max\{n,m\})/4$，即 $\lfloor\frac{nm-n}{4}\rfloor=\lfloor\frac{m^2-m}{4}\rfloor+\lfloor\frac{(n-m)m-(n-m)}{4}\rfloor$ 恒成立。这是因为 $(n-m)m-(n-m)=(n-m)(m-1)$ 一定是 $4$ 的倍数，$n-m$ 和 $m-1$ 都是偶数。

所以对于奇数的情况，我们只要构造一个 $m\times m$ 的解，然后构造一个 $(n-m)\times m$ 的解，依然顶到了操作数上界，构造是最优的。

至于 $m\times m$ 的解的构造，仿照上文给的三个例子即可，就是每次铺边界 $2$ 格，然后缩成 $(m-2)\times (m-2)$ 继续做。

---

### 题解 8：题解：AT_arc226_c [ARC226C] Square Corner Packing

- 作者：yang_cm（UID 715447）
- 发布时间：2026-11-24 21:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/76y1ckmy

https://www.luogu.com.cn/problem/AT_arc226_c

爵士好题。

当 $H,W$ 全是偶数的时候可以用 $2\times2$ 的正方形填满，有一个偶数的时候也可以一样。

我们考察 $H=W$ 并且是奇数的情况，首先就是直接拿正方形填，你发现这样会浪费巨量空间，于是你考虑把她们都错位一下，构成一个中心对称的东西：

![image.png](https://cdn.luogu.com.cn/upload/image_hosting/xl1afjd1.webp)

这个时候你发现四个角又可以操作一次，这种构造是足够优的。

考虑 $7\times 7$ 乃至更大的奇边长正方形如何构造，采取同样的构造方式，此时内部变为一个比原问题小 $2$ 的子问题，归纳解决。

然后考虑如何扩展到 $H\not= W$ 且全为奇数的情况，此时我们把她切成一个正方形和一个矩形，矩形是一奇一偶的，正方形采用上述构造即可。

---

### 题解 9：题解：AT_arc226_c [ARC226C] Square Corner Packing

- 作者：WaterM（UID 943083）
- 发布时间：2026-08-12 18:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xhdhl4es

我已急哭。

首先愣了 24h，为什么答案不是 $\lfloor \frac n2 \rfloor \lfloor \frac m2 \rfloor$。

考虑一个很松的下界，就是这个。

然后这个东西当 $n$ 或 $m$ 为偶数的时候就是答案，因为考虑每次放置会使得两行的可用格子减二。

最后必然会剩下来一行或一列没填满；$n,m$ 都是偶数就恰好填满。

然后当 $n,m$ 都是奇数的时候怎么办。沿用刚刚的分析，我希望最后每行每列都只剩下一个格子没填满。这个能做到吗？

首先对于一个矩形（$n<m$），我可以划分成 $n\times n$ 的正方形和 $n\times (m-n)$ 的矩形。而 $m-n$ 是偶数，可以满足。于是只考虑边长为奇数的正方形的情形。

$n=1$ 的时候可以达到。

$n=3$ 的时候发现不能达到。

然后 $n\equiv 1\pmod 4$ 的时候是可以的。具体地，我形如这样：
![](https://cdn.luogu.com.cn/upload/image_hosting/ntes3bmp.png)

然后中间空的一块递归构造。就可以满足要求。

而对于 $n\equiv 3\pmod 4$ 的情形，考虑同样的方法递归构造，最终会损失 $1$ 的收益。我们希望说明达不到每行每列恰空一格的理论上界。

额这个是平凡的，因为若达到，就会有总面积 $n(n-1)$ 是 $4$ 的倍数，显然矛盾。所以得证。

综上做完了。

---

### 题解 10：题解：AT_arc226_c [ARC226C] Square Corner Packing

- 作者：aaron0919（UID 818165）
- 发布时间：2026-08-10 08:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vfvp4137

找规律题被猜出来了。

$h,w$ 都是偶数是好做的，有一个是偶数也是简单的，因为每行或列总有一个匹配不上，此时直接填 $2\times2$ 是对的。

考虑都是奇数怎么做。以下是赛时思路。

先画一个 $5\times5$ 的。

找不到赛时截的图了，就这个：

```
#$$ #
 $$%%
&& %%
&&@@
# @@#
```

发现尽力了，那就看 $7\times7$，赛时画的。

![](https://page.xo.je/aaron0919_public/7b2fb8114c352b565e3576e08274e717.png)

此时还看不出来什么，但是感觉很有规律，因此再画一个 $9\times9$ 的，还是赛时的图。

![](https://page.xo.je/aaron0919_public/d9ff9bcf1718300b62606cb928210ebd.png)

此时做法已经呼之欲出了，每次可以剥掉最外面两层然后递归。

再思索一下 $h\not=w$ 怎么做，发现可以截出来一个 $h=w$ 的，剩下的用一奇一偶填就对了。

然后有一个非常有趣且简单的写法，对于两个都是奇数的情况，我们可以直接每次递归的时候把四个角填了，直到递归到 $h',w'<3$，剩下的可以有填就填。

具体来说应该是先填成左边的样子，然后有填就填就是右边的样子，也就是答案。

```
#.......#....         #$$%%@@.#&&**
.............         .$$%%@@$$&&**
..#...#......         @@#&&.#$$**&&
.............         @@.&&**%%**&&
.............   ==>   %%**.**%%&&**
.............         %%**&&.@@&&**
..#...#......         $$#.&&#@@**&&
.............         $$@@%%$$.**&&
#.......#....         #.@@%%$$#....
```

[赛时实现。](https://atcoder.jp/contests/arc226/submissions/78258208)

---

### 题解 11：题解：AT_arc226_c [ARC226C] Square Corner Packing

- 作者：Louis_lxy（UID 1203411）
- 发布时间：2026-08-28 17:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/scakg2rx

有意思的手玩题，不知道如何证明做法正确性。

首先我们猜测，若 $H$、$W$ 中有至少一者为偶数，则直接用 $2 \times 2$ 的矩形平铺即可最优。

则我们考虑 $H$、$W$ 均为奇数时如何做，考虑一种简单情况 $H=W$。

若 $H=3$，那么原先的方案仍最优，考虑 $H=5$，你会得到一种类似风车形的构造方式，这点别的题解讲的很清楚，不多重复（事实上这也不是难点）。

那如何拓展呢？

你可以写个暴搜（暴力枚举每个点作为左上角的正方形大小。需要一点点剪枝才能得到 $H=7$ 的方案），不难发现 $H=7$ 就是删掉一个 $H=5$ 的矩形后用 $2\times 2$ 的矩形平铺。

更大的呢？我们发现刚才那种风车形的构造的基础还是 $2 \times 2$ 的矩形，只是先挖掉了四个角而已，类似的，我们对 $9 \times 9$ 的矩形先构造如上风车形的方案，这种方式会让 $H \gets H - 4$，继续递归处理即可。

因此若 $H \bmod 4 = 1$，我们都能如上处理，依据 $H = 7$ 的方案，我们猜测 $H \bmod 4 = 3$ 的情况是先挖去一个 $H - 2$ 大小的矩形，然后用 $2 \times 2$ 的矩形填。

那 $H \ne W$ 的情况呢？由于 $H$、$W$ 均为奇数，则 $|H-W|$ 为偶数，因此如果我们挖去一个尽可能大的正方形，剩下的是一个有一条边为偶数的矩形，用 $2 \times 2$ 的矩形填即可。

正确性证明我也不会。

---

### 题解 12：题解：AT_arc226_c [ARC226C] Square Corner Packing

- 作者：__biu_biu_biu__（UID 1238483）
- 发布时间：2026-08-10 19:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5k3uaf0o

超燃找规律，感谢这个题目让我再次夺得金 perf。

首先我们发现当矩形 $h,w$ 至少一个为偶数时，直接用 $2\times 2$ 的正方形覆盖即可。

![](https://cdn.luogu.com.cn/upload/image_hosting/64t1njry.png)


但是当 $h,w$ 均为奇数时，如果还是这样覆盖的话，就会剩下很长的一小条空白，会导致取不到最优。

我们先从 $h=w$ 为奇数时思考，此时我们可以构造出这样一种方案，先填一个大的正方形占住四个角，然后再往里填 $2\times 2$ 的正方形即可。这样可以填一圈：

![](https://cdn.luogu.com.cn/upload/image_hosting/l0e1txbq.png)

然后继续递归，这样填可以比直接填多填 $O(1)$ 个正方形。

现在考虑拓展到 $h,w$ 均为任意奇数的矩形，考虑将其拆成若干个奇数边长的正方形和偶数边长的矩形，优先考虑第一种情况。拆分可以按最长的边来拆，时间复杂度 $O(h\times w)$。

:::info[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
struct node {
	int a, b, c;
};
vector <node> ans;
void print1(int y, int k1, int k2) {//奇数
	if(y <= 1) return ;
	ans.push_back({1 + k1, 1 + k2, y - 1});
	for(int i = 2; i <= y - 2; i += 2) {
		ans.push_back({1 + k1, i + k2, 1});
	}
	for(int i = 2; i <= y - 2; i += 2) {
		ans.push_back({i + k1, y - 1 + k2, 1});
	}
	for(int i = 3; i <= y - 2; i += 2) {
		ans.push_back({i + k1, 1 + k2, 1});
	}
	for(int i = 3; i <= y - 2; i += 2) {
		ans.push_back({y - 1 + k1, i + k2, 1});
	}
	print1(y - 4, k1 + 2, k2 + 2);
}
void print2(int y, int k1, int k2) {//偶数
	for(int i = 1; i < y; i += 2) {
		for(int j = 1; j < y; j += 2) {
			ans.push_back({i + k1, j + k2, 1});
		}
	}
}
void dfs(int x, int y, int k1, int k2) {
	if(x <= 1 || y <= 1) return ;
	if(x % 2 == 0 || y % 2 == 0) {
		for(int i = 1; i < x; i += 2) {
			for(int j = 1; j < y; j += 2) {
				ans.push_back({i + k1, j + k2, 1});
			}
		}
		return ;
	}
	else {
		int l = min(x, y);
		if(l % 2 == 1) print1(l, k1, k2);
		if(l == x) {
			dfs(x, y - x, k1, k2 + x);
		}
		else dfs(x - y, y, k1 + y, k2);
	}
}
int main() {
	int t;
	cin >> t;
	while (t--) {
		ans.clear();
		int h, w;
		cin >> h >> w;
		dfs(h, w, 0, 0);
		cout << ans.size() << '\n';
		for(int i = 0; i < ans.size(); i++) {
			cout << ans[i].a << ' ' << ans[i].b << ' ' << ans[i].c << '\n';
		}
	}
}
```
:::

---

### 题解 13：题解：AT_arc226_c [ARC226C] Square Corner Packing

- 作者：AC_love（UID 186472）
- 发布时间：2026-08-10 14:05
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/inetqsez

考虑如果你的矩形长和宽有一个是偶数，那你直接用 $2 \times 2$ 的正方形平铺就行了。

对于边长都是奇数的矩形，显然可以把它拆成一个边长为奇数的正方形，和一个边长为一奇一偶的矩形。

边长为一奇一偶的矩形直接平铺，考虑边长为奇数的正方形怎么做。

对于一个 $3 \times 3$ 的正方形，你只能放一个正方形进去，没啥其他办法。

对于一个 $5 \times 5$ 的正方形，如果你用 $2 \times 2$ 的正方形平铺，你只能铺 $4$ 个，但如果你稍微调整四个正方形的位置，你发现可以把四个角空出来，额外放一个大正方形：

| 5 | 1 | 1 |   | 5 |
|:-:|:-:|:-:|:-:|:-:|
|   | 1 | 1 | 2 | 2 |
| 4 | 4 |   | 2 | 2 |
| 4 | 4 | 3 | 3 |   |
| 5 |   | 3 | 3 | 5 |

你发现这种构造可以推广，比如对于 $7 \times 7$ 的正方形，有如下构造：

| 9 | 1 | 1 | 2 | 2 |   | 9 |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
|   | 1 | 1 | 2 | 2 | 3 | 3 |
| 8 | 8 |   |   |   | 3 | 3 |
| 8 | 8 |   |   |   | 4 | 4 |
| 7 | 7 |   |   |   | 4 | 4 |
| 7 | 7 | 6 | 6 | 5 | 5 |   |
| 9 |   | 6 | 6 | 5 | 5 | 9 |

发现中间会剩下一个 $3 \times 3$ 的正方形，采用 $3 \times 3$ 的构造即可。

同理，对于 $9 \times 9$ 的正方形，采用这种构造，中间会剩下 $5 \times 5$ 的正方形，采用 $5 \times 5$ 的构造即可。

以此类推，我们可以对所有边长为奇数的正方形构造出一个最优解。

[code](https://atcoder.jp/contests/arc226/submissions/78260225)

---

