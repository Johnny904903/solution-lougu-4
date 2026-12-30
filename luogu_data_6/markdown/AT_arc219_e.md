# AT_arc219_e [ARC219E] Equal Distribution

- 难度：省选/NOI−（difficulty=6）
- 标签：构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc219_e

## 题目描述

有一个形状为 $2H \times 2W$ 的蛋糕，蛋糕每个格子用 $(i,j)$ 表示，其中 $i$ 表示从上往下的第 $i$ 行，$j$ 表示从左往右的第 $j$ 列。如果 $S_{i,j}=$ 'o'，则 $(i,j)$ 位置上有一颗草莓；如果 $S_{i,j}=$ 'x'，则该格没有草莓。保证恰好有 $2HW$ 个格子上有草莓。

请将蛋糕的每个格子分配到 A、B 两个区域中，分配需要满足如下所有要求：

- 任意一个格子必须且仅属于 A、B 两个区域之一。
- 区域 A、B 都是连通的。即，对任何属于同一区域中的两个格子，可以只经过与该区域内的相邻格子（共享边）多次移动，从其中一个格子移动到另一个格子。
- 区域 A、B 各恰好包含 $2HW$ 个格子。
- 区域 A、B 各恰好包含 $HW$ 颗草莓。

可以证明，总存在一种分割方式满足上述所有条件。

你将会得到 $T$ 组测试数据，请依次解答每组数据。

## 输入格式

输入通过标准输入给出，格式如下：

> $T$  
> $\text{case}_1$  
> $\text{case}_2$  
> $\vdots$  
> $\text{case}_T$

每组测试数据的格式如下：

> $H$  $W$  
> $S_{1,1} S_{1,2} \ldots S_{1,2W}$  
> $S_{2,1} S_{2,2} \ldots S_{2,2W}$  
> $\vdots$  
> $S_{2H,1} S_{2H,2} \ldots S_{2H,2W}$

## 输出格式

请按顺序输出每组测试数据的答案，每组之间用换行分隔。

对于每组测试数据，输出格式如下：

> $X_{1,1} X_{1,2} \ldots X_{1,2W}$  
> $X_{2,1} X_{2,2} \ldots X_{2,2W}$  
> $\vdots$  
> $X_{2H,1} X_{2H,2} \ldots X_{2H,2W}$

其中，若 $(i,j)$ 属于区域 A，则 $X_{i,j}$ 输出 'A'；否则输出 'B'。

如果有多种合法分区方案，输出任意一种均可。

## 样例

### 样例输入 #1

```text
3
1 1
ox
xo
1 2
oxxx
ooxo
2 3
oooxxx
oooxxx
xoxxxx
xooooo
```

### 样例输出 #1

```text
AA
BB
AAAB
ABBB
AAABBB
AAAAAB
ABABAB
ABBBBB
```

## 提示

### 样例解释 1

以第一个测试数据为例。

在样例输出中，区域 A、B 都是连通的且各有两个格子。同时区域 A 包含了 $(1,1)$ 位置的草莓，区域 B 包含了 $(2,2)$ 位置的草莓。

另外，例如如下输出也是合法解：

```
AB
AB
```

### 数据范围

- $1 \leq T$
- $1 \leq H \leq W$
- $H \times W \leq 10^6$
- $S_{i,j}$ 为 'o' 或 'x'
- 恰好有 $2HW$ 个 $(i,j)$ 满足 $S_{i,j}=$ 'o'
- 所有测试数据中 $\sum H \times W \leq 10^6$
- $T, H, W$ 均为整数。

由 ChatGPT 5 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解：AT_arc219_e [ARC219E] Equal Distribution

- 作者：Shellchen（UID 935896）
- 发布时间：2026-05-14 18:43
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/j0zhc9pq

何意味？？？

大胆强化问题，假设图是一个环，环长为 $4HW$，上面有 $2HW$ 个 `o`，要把环分成两个长度为 $2HW$ 的连续段，使得每段中都有 $HW$ 个 `o`。

那么这个问题是好做的。显然一定会有一个段满足条件。
:::info[证明（不是很重要）]
显然相邻段的 `o` 个数最多相差 $1$。所以如果没有出现 $HW$ 个 `o` 的段，那么一定是所有段的 `o` 个数都大于或小于 `o`。

于是考虑对称的两个段，它们的 `o` 个数要么都大于 $HW$ 要么都小于 $HW$，总数就一定不是 $2HW$。矛盾。

原命题得证。
:::
那我们扫一遍所有段，找到答案直接输出就行了。这里是 $O(HW)$ 的。

接下来就是考虑如何把网格图变成环了。搬一张官解里的图：

![](https://img.atcoder.jp/arc219/E_edit.png)

就这么做完了。
:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define fi first
#define se second
#define lowbit(x) ((x)&(-(x)))
const int N=2e6+10,mod=998244353;
string g[N];
string t;
vector<int>p[N];
void solve()
{
	int h,w;
	cin>>h>>w;
	h<<=1,w<<=1;
	for(int i=1;i<=h;i++) p[i].resize(w+1),cin>>g[i],g[i]=' '+g[i];
	t=" ";
	int ti=0;
	for(int i=1;i<=w;i++) t+=g[1][i],p[1][i]=++ti;
	for(int i=w;i>=1;i--)
	{
		if(i%2==w%2) for(int j=2;j<=h;j++) t+=g[j][i],p[j][i]=++ti;
		else for(int j=h;j>=2;j--) t+=g[j][i],p[j][i]=++ti;
	}
	int s=0;
	for(int i=1;i<=h*w/2;i++) s+=(t[i]=='o');
	int pos=1;
	while(s!=h*w/4)
	{
		s-=(t[pos]=='o');
		s+=(t[pos+h*w/2]=='o');
		pos++;
	}
	for(int i=1;i<=h;i++)
	{
		for(int j=1;j<=w;j++)
		{
			if(p[i][j]>=pos&&p[i][j]<pos+h*w/2) cout<<'A';
			else cout<<'B';
		}
		cout<<'\n';
	}
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int t;
	cin>>t;
	while(t--) solve();
	return 0;
}
```
:::

---

### 题解 2：题解：AT_arc219_e [ARC219E] Equal Distribution

- 作者：dongzirui0817（UID 905593）
- 发布时间：2026-05-31 21:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/oqw8emb5

先来看一个简化版题目。

:::info[简化版]{open}
给一个 $4HW$ 的环，现在要截取长度为 $2HW$ 的连续的一段，使得该段中正好有 $HW$ 个草莓。
:::

这太好做了，暴力枚举连续的那一段，然后前缀和 $O(1)$ 判有没有 $HW$ 个草莓。时间复杂度 $O(HW)$。

回到原问题，这个问题能不能转成上面的问题呢？

显然是可以的。我们可以这样构造环。

![](https://cdn.luogu.com.cn/upload/image_hosting/4bgrzuft.png)

于是做完了。

:::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int T, h, w;
string s[2000010];
int f[8000010];

int F(int x, int y) {
	if (x == 1) return y;
	if (y & 1) return w + (w - y) * (h - 1) + (h - x + 1);
	return w + (w - y) * (h - 1) + x - 1;
}

pair <int, int> G(int id) {
	if (id <= w) return {1, id};
	int y = w - (id - w - 1) / (h - 1);
	id -= w + (w - y) * (h - 1);
	if (y & 1) return {h - id + 1, y};
	else return {id + 1, y};
}

int main() {
	cin >> T;
	for ( ; T-- ; ) {
		cin >> h >> w;
		h *= 2, w *= 2;
		for (int i = 1 ; i <= h ; i++)
			cin >> s[i], s[i] = " " + s[i];
//		for (int i = 1 ; i <= h ; i++) {for (int j = 1 ; j <= w ; j++) cout << G(F(i, j)).first << " " << G(F(i, j)).second << endl;}
		for (int i = 1 ; i <= h * w ; i++)
			if (s[G(i).first][G(i).second] == 'o') f[i] = 1;
			else f[i] = 0;
		for (int i = h * w + 1 ; i <= 2 * h * w ; i++) f[i] = f[i - h * w];
		for (int i = 1 ; i <= 2 * h * w ; i++) f[i] += f[i - 1];
		for (int i = 1 ; i <= h * w ; i++) {
			int j = i + h * w / 2 - 1;
			int res = f[j] - f[i - 1];
			if (res == h * w / 4) {
				for (int x = 1 ; x <= h ; x++) {
					for (int y = 1 ; y <= w ; y++)
						if (i <= F(x, y) && F(x, y) <= j) putchar('A');
						else putchar('B');
					puts("");
				}
				break;
			}
		}
	}
	return 0;
}
```
:::

---

### 题解 3：题解：AT_arc219_e [ARC219E] Equal Distribution

- 作者：lkrqwq（UID 764666）
- 发布时间：2026-05-13 15:12
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5pxoiegj

考虑先找出网格的一个哈密顿环（先把第一列走掉，然后从最后一行开始 S 形往上爬），找到一个 `o` 数量为 $HW$ 的长度为 $2HW$ 的环状区间再染色即可。设 $f_i$ 为以 $i$ 为起点的这种区间中 `o` 的个数，我们有两个条件：

- $|f_i - f_{i + 1}| \le 1$。

- $f_i + f_{i + 2HW} = 2HW$。

也就是必然存在一对 $(f_i, f_{i + 2HW})$ 使得 $f_i \le HW$ 且 $f_{i + 2HW} \ge HW$ 或相反。又因为条件一可得 `o` 的数量构成一个连续区间，所以必然存在一个区间使得其中 `o` 的数量为 $HW$。

代码非常好写。

```
/*
 * author: LostKeyToReach
 * created time: 2026-05-10 21:07:00
 */
#include <bits/stdc++.h>
#define int long long
#define vi std::vector<int>
#define eb emplace_back
using ll = long long;
using pii = std::pair<int, int>;
#define all(x) (x).begin(),(x).end()
#define sz(x) ((int)(x).size())
#define chkmax(x, y) x = std::max(x, y)
#define chkmin(x, y) x = std::min(x, y)
int fio = (std::cin.tie(0)->sync_with_stdio(0), 0);
constexpr int N = 2e6 + 5;
int h, w;
std::string s[N], res[N];
int32_t main() {
    int t; std::cin >> t;
    while (t--) {
        std::cin >> h >> w;
        for (int i = 0; i < h * 2; ++i)
            std::cin >> s[i];
        std::string t = "";
        std::vector<pii> id;
        for (int i = 0; i < h * 2; ++i)
            t += s[i][0], id.eb(i, 0);
        for (int i = h * 2 - 1; i >= 0; --i) {
            if (((h * 2 - 1 - i) & 1) == 0)
                for (int j = 1; j < w * 2; ++j)
                    t += s[i][j], id.eb(i, j);
            else
                for (int j = w * 2 - 1; j >= 1; --j)
                    t += s[i][j], id.eb(i, j);
        }
        int cnt = 0, s = -1;
        for (int i = 0; i < 2 * h * w; ++i)
            cnt += t[i] == 'o';
        for (int i = 0; i < 4 * h * w; ++i) {
            if (cnt == h * w) {s = i; break;}
            cnt += (t[(i + 2 * h * w) % (4 * h * w)] == 'o') - (t[i] == 'o');
        }
        for (int i = 0; i < h * 2; ++i) {
            res[i] = "";
            for (int j = 0; j < w * 2; ++j)
                res[i] += "B";
        }
        for (int i = 0; i < 2 * h * w; ++i) {
            auto [x, y] = id[(s + i) % (4 * h * w)];
            res[x][y] = 'A';
        }
        for (int i = 0; i < h * 2; ++i)
            std::cout << res[i] << "\n";
    }
}
```

---

### 题解 4：题解：AT_arc219_e [ARC219E] Equal Distribution

- 作者：cbcyh（UID 1597658）
- 发布时间：2026-06-07 11:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/284wctx4

把网格图转化为环，然后滑动窗口寻找环上满足条件的一段，找到之后还原到网格图上即可。  
:::info[转化方法]
先让第 $1$ 行、第 $1$ 列和最后一列两两连边，再把第 $2$ 列到第 $2N-1$ 列的点除去第 $1$ 行的点后两两连边，然后把这些列按照蛇形连接起来即可。( 具体见下图，画的有点难看轻喷 )  
![](https://cdn.luogu.com.cn/upload/image_hosting/cd71tfdq.png)
:::
时间复杂度 $\mathcal{O}(NM)$。  
[AC link](https://atcoder.jp/contests/arc219/submissions/76497519)  
:::success[代码]
~码风自我感觉良好~
```
#include <bits/stdc++.h>
using namespace std;
#define ll long long

const int N = 2000100;

int test, n, m;
char input[N];
vector<string> s;
vector<array<int, 2> > v;

inline void solve ();

int main() {
	for (scanf("%d", &test); test--; solve());
	return 0;
}

inline void solve () {
	s.clear(), v.clear();
	scanf("%d%d", &n, &m); n <<= 1, m <<= 1; s.resize(n + 2);
	for (int i = 1; i <= n; i++) {
		s[i].resize(m + 2); scanf("%s", input + 1);
		for (int j = 1; j <= m; j++) s[i][j] = input[j];
	}
	for (int i = 1; i <= m; i++) v.push_back({s[1][i] == 'o', i});
	int x = m;
	while (x) {
		for (int i = 2; i <= n; i++) v.push_back({s[i][x] == 'o', (i - 1) * m + x});
		for (int i = n; i >= 2; i--) v.push_back({s[i][x - 1] == 'o', (i - 1) * m + x - 1});
		x -= 2;
	}
	int cnt = 0, i, j;
	for (int i = 0; i < n * m / 2; i++) cnt += v[i][0];
	if (cnt == n * m) {
		i = 0, j = n * m / 2 - 1;
	} else {
		i = 1, j = n * m / 2;
		while (i) {
			cnt += v[j][0], cnt -= v[i - 1][0];
			if (cnt == n * m / 4) break;
			i = (i + 1) % (n * m), j = (j + 1) % (n * m);
		}
	}
	for (int k = i; k <= j; k++) { int x = (v[k][1] + m - 1) / m, y = v[k][1] - (x - 1) * m; s[x][y] = 'A'; }
	for (int i = 1; i <= n; i++) for (int j = 1; j <= m; j++) if (s[i][j] != 'A') s[i][j] = 'B';
	for (int i = 1; i <= n; i++) printf("%s\n", s[i].c_str() + 1);
	return;
}
```
:::

---

### 题解 5：题解：AT_arc219_e [ARC219E] Equal Distribution

- 作者：OrangeCRT（UID 982681）
- 发布时间：2026-05-14 22:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8d0mvyzr

考虑将原图划分成两个大小相等且联通的区域 $A_0,B_0$，设它们 $0$ 的个数的差为 $x_0$。此时不难发现 $x_0$ 是 $2$ 的倍数，我们希望 $x=0$。

考虑不断调整，每次将一个本来属于 $A$ 的位置划给 $B$，再把一个本来属于 $B$ 的位置划给 $A$。最后使得 $A_0$ 和 $B_0$ 地位交换，$x$ 变为 $-x$。

由于每次 $x$ 的变化量是正负 $2$，推广零点存在定理可知，调整的过程中至少有一个 $x=0$ 的位置。

由于长宽都 $\ge2$，容易找到一种调整方法。官方题解本质和这个相同。

---

### 题解 6：题解：AT_arc219_e [ARC219E] Equal Distribution

- 作者：沉石鱼惊旋（UID 516346）
- 发布时间：2026-05-13 13:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jec8gbp5

考虑在一维的情况上怎么做，就是一个 $2n$ 的**环**选 $n$ 个位置使得恰好两个部分都包含了 $n/2$ 个关键点。

维护滑动窗口，每次窗口右移一位变化量只会是 $0,\pm 1$，所以肯定存在一个时刻恰好包含 $n/2$ 个关键点。

而我们在二维上想办法把他也变成一维的环状即可，最简单的就是网格图上找一条哈密顿回路。

长宽都是偶数，一个显然的构造是：

![](https://testingcf.jsdelivr.net/gh/Caylex09/img@main/images/20260511/142205016.png)

即可把二维问题转化为一维问题。此时任意选一个区间剥掉，选出来的区间和剩下的区域一定在原来的网格图上形成连通块。然后维护一个滑动窗口内部的关键点数量即可。

<https://atcoder.jp/contests/arc219/submissions/75706416>

---

### 题解 7：题解：AT_arc219_e [ARC219E] Equal Distribution

- 作者：Solwek（UID 684960）
- 发布时间：2026-05-13 10:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/sjyoow7l

感觉是经典 trick 啊，还是做得慢了。

二维问题先考虑一维怎么做，一维问题就是给你一个环，每个点有 $0,1$ 点权，然后你要找到一个长度为 $2hw$ 的区间，使得这个区间恰好有 $hw$ 个 $1$，你发现一定会有解，所以直接枚举右端点找到这个区间即可。

那么对于这个二维问题，我们只需要构造一个路径，使得其首尾相接成环，并且任意一个区间的点拿出来都是连通的就可以转化为一维问题，然后你发现这个玩意用脚构造，于是做完了。

```cpp
#include<bits/stdc++.h>
using namespace std;

const int N=4000010;
vector<char>s[N>>1],ans[N>>1];
int x[N],y[N],val[N],tot;
void add(int i,int j){
	tot++;
	x[tot]=i;y[tot]=j;
	val[tot]=(s[i][j]=='o');
}
signed main(){
    ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0); 
    int T;
    cin>>T;
	while(T--){
  		int h,w;
  		cin>>h>>w;
  		int n=2*h,m=2*w;
  		for(int i=1;i<=n;i++){
  			string t;
			cin>>t;
			s[i].resize(m+1);
			ans[i].resize(m+1);
			for(int j=1;j<=m;j++)
				s[i][j]=t[j-1];	
		}
  		for(int i=1;i<=n;i++)
  			for(int j=1;j<=m;j++)
  				ans[i][j]='B';
  		tot=0;
		for(int i=1;i<=m;i++)add(1,i);
		for(int i=2;i<=n;i++)add(i,m);
		for(int i=n;i>=2;i--){
			if((n-i)&1){
				for(int j=1;j<m;j++)add(i,j);
			}else{
				for(int j=m-1;j>=1;j--)add(i,j);
			}
		}
		for(int i=1;i<=tot;i++)val[i]+=val[i-1];
		for(int i=2*h*w;i<=tot;i++){
			if(val[i]-val[i-2*h*w]==h*w){
				for(int j=i-2*h*w+1;j<=i;j++)
					ans[x[j]][y[j]]='A';
				break;
			}
		}
		for(int i=1;i<=n;i++){
			for(int j=1;j<=m;j++)cout<<ans[i][j];
			cout<<'\n';
		}
		for(int i=1;i<=n;i++){
			s[i].clear();ans[i].clear();
			s[i].shrink_to_fit();
			ans[i].shrink_to_fit();
		}
    }

    return 0;
}
```

---

### 题解 8：arc219e

- 作者：__Inv_day_in_R__（UID 774202）
- 发布时间：2026-05-11 16:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/116slfxn

首先构造一条蛇形哈密顿环，不难发现环上必然存在连续的 $2HW$ 个点包含 $HW$ 个草莓，滑动窗口即可。

由于每次滑动草莓数量改变量必然是 $-1,0,1$ 中一个，环上任选一种不相交的划分，根据介值定理，存在性是显然的。

代码太好写就不放了。

---

### 题解 9：题解：AT_arc219_e [ARC219E] Equal Distribution

- 作者：C202301（UID 975726）
- 发布时间：2026-06-14 11:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8bg1r5dp

很神奇的构造题。

发现人脑构造二维的问题是很困难的，但是容易构造网格的哈密顿回路，也就是说这个二维的网格图是可以等价于一个一维的环的。而环上的问题是好做的（且一定是有解的），那么直接做即可。

::::info[一定有解]
反证法。假设不存在，则环上的任意一种解一半一定 $<HW$，一半一定 $>HW$，而相邻的两种方案每次的变化量的绝对值最多是 $1$，那么一定经过 $HW$，与原假设矛盾，因此一定存在均匀切割的方案。
::::

代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;
constexpr int N = 5e6;
int h, w;
vector<int> v[N + 5], t;
vector<pair<int, int> > u;
vector<char> k[N + 5];
char ch;
int main() {
  int _;
  cin >> _;
  while(_--) {
    cin >> h >> w;
    t.clear();
    u.clear();
    for(int i = 0; i < h + h; ++i) {
      v[i].clear();
      k[i].clear();
      for(int j = 1; j <= w + w; ++j) {
        cin >> ch;
        if(ch == 'o') v[i].push_back(1);
        else v[i].push_back(0);
        k[i].push_back('B');
      }
    }
    for(int i = w + w - 1; i >= 0; --i) 
      t.push_back(v[0][i]), u.push_back({0, i});
    for(int i = 0; i < w + w; i += 2) {
      for(int j = 1; j < h + h; ++j)
        t.push_back(v[j][i]), u.push_back({j, i});
      for(int j = h + h - 1; j >= 1; --j)
        t.push_back(v[j][i + 1]), u.push_back({j, i + 1});
    }
    int p = t.size();
    int z;
    for(int i = 0; i < p; ++i) t.push_back(t[i]);
    for(int i = 1; i < t.size(); ++i) {
      t[i] += t[i - 1];
      if(i == p / 2 - 1) {
        if(t[i] == h * w) {z = i; break;}
      } 
      if(i > p / 2 - 1) {
        if(t[i] - t[i - p / 2] == h * w) {z = i; break; }
      }
    }
    for(int j = z - p / 2 + 1; j <= z; ++j)
      k[u[j].first][u[j].second] = 'A';
    for(int i = 0; i < h + h; ++i) {
      for(int j = 0; j < w + w; ++j) cout << k[i][j];
      cout << endl;
    }
  }
  return 0;
}
```

---

