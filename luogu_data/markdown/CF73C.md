# CF73C LionAge II

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF73C

## 题目描述

瓦西亚正在玩 LionAge II。厌倦了与“愚蠢的计算机”对战，他安装了热门的 MMORPG，与朋友一起战斗。瓦西亚为自己的角色想了一个名字 —— 一个由小写拉丁字母组成的非空字符串 $s$。但为了不在朋友面前“装样子”，他决定将角色名中不超过 $k$ 个字母修改为其它字母，使新的名字尽可能“悦耳”。一串字符串的“悦耳度”定义如下：对于每一对相邻字母 $x$ 和 $y$（$x$ 紧邻在 $y$ 之前），会向总分中加上 $c(x,y)$ 的奖励。你的任务是计算，最多允许修改 $k$ 个字母后，瓦西亚的角色名称最多能获得多少“悦耳度”。

## 输入格式

第一行包含角色名称 $s$ 和整数 $k$，满足 $0 \leq k \leq 100$。非空字符串 $s$ 的长度不超过 $100$。

第二行包含整数 $n$，表示带有额外“悦耳度”奖励的字母对数量，满足 $0 \leq n \leq 676$。

接下来的 $n$ 行，每行描述一对字母“$x$ $y$ $c$”，表示连续出现的 $xy$ 将会带来 $c$ 的奖励（$x, y$ 为小写拉丁字母，$-1000 \leq c \leq 1000$）。保证输入数据中不会出现重复的 $x\ y$ 对。

## 输出格式

输出一个整数，表示经过最多 $k$ 次修改后能获得的最大“悦耳度”。

## 样例

### 样例输入 #1

```text
winner 4
4
s e 7
o s 8
l o 13
o o 8
```

### 样例输出 #1

```text
36
```

### 样例输入 #2

```text
abcdef 1
5
a b -10
b c 5
c d 5
d e 5
e f 5
```

### 样例输出 #2

```text
20
```

## 提示

在第一个样例中，最“悦耳”的角色名将会是 $looser$。容易计算其“悦耳度”为 $36$。

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解 CF73C 【LionAge II】

- 作者：基地A_I（UID 147511）
- 发布时间：2019-10-28 23:21
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/igb3t6bk

简单dp题，但是我太弱了，只好来写一写

------------

设 $f[i][j][y]$ 表示前 $i$ 个字符， 修改 $j$ 次， 这一位字符是 $y$ 的最大默契度

进而可以退出方程

$$f[i][j][y]=\max\{f[i][j][y],f[i-1][j-1][x]+C(x,y)\}(y !=S_i)$$

$$=\max\{f[i][j][y],f[i-1][j][x]+C(x,y)\}(y==S_i)$$

（括号里是条件）

枚举 $x$ ， $C(x,y)$ 就是题目中给出 $x,y$ 相邻的价值

------------

初始化：

```cpp
memset(f, 0xaf, sizeof(a));
for(int i=0;i<26;++i)
	if(i+'a' == s[0]) f[1][0][i] = 0;
   else f[1][1][i] = 0;
```

（带着大家复习一下 ``memset(f, 0xaf, sizeof(f))`` 是赋极小值）

把有用的状态，或者说存在的状态理出来，其他的状态赋极小值，不能从那些状态转移过来。只有在dp的过程中，哪些状态才可以不断有值。

------------

统计答案：

$$ans=\max\{f[len][i][j]\}(0<=i<=k)(0<=j<26)$$

------------

Code

```cpp
#include<algorithm>
#include<iostream>
#include<cstring>
#include<cstdio>
#include<cmath>
#include<map>
#define INF 0x3f3f3f3f
using namespace std;
inline int read() {
	int x=0,f=1; char ch=getchar();
	while(ch<'0' || ch>'9') { if(ch=='-') f=-1; ch=getchar(); }
	while(ch>='0'&&ch<='9') { x=(x<<3)+(x<<1)+(ch^48); ch=getchar(); }
	return x * f;
}
const int N = 107;
int k,n;
string s;
map<string,int> C;
int f[N][N][30];
int main()
{
	cin>>s; k = read(), n = read();
	for(int i=1;i<=n;++i) {
		string a,b,c; cin>>a>>b;
		c = a+b; C[c] = read();
	}
	memset(f, 0xaf, sizeof(f));	//所有状态都没有
	for(int i=0;i<26;++i)
		if(i+'a' == s[0]) f[1][0][i] = 0;
		else f[1][1][i] = 0; 
	for(int i=2;i<=s.length();++i)
		for(int j=0;j<=min(i,k);++j)
			for(int x=0;x<26;++x)
				for(int y=0;y<26;++y) {
					string chx,chy,ch;
					chx = x+'a', chy = y+'a';
					ch = chx + chy;
					if(y+'a' == s[i-1]) {	//字符串的s_i 小一位 
						f[i][j][y] = max(f[i][j][y],f[i-1][j][x]+C[ch]);
					} else if(j>0) {
						f[i][j][y] = max(f[i][j][y],f[i-1][j-1][x]+C[ch]);
					}
				}
	int ans = -INF;
	for(int i=0;i<=k;++i)
		for(int j=0;j<26;++j)
			ans = max(ans,f[s.length()][i][j]);
	printf("%d\n",ans);
	return 0;
}
/*
akcbd 2
3
a d 55
b z 100
b c 50

155
*/
```

------------

不妨点个赞吧（~~虽然在洛谷做这种CF题的人少~~）

---

### 题解 2：题解：CF73C LionAge II

- 作者：tinalu（UID 1436220）
- 发布时间：2025-10-03 16:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/eb3d9bdt

## 题目思路
~~这题为什么是绿题~~

看到这题的数据范围，第一反应就是 **DP**。

设 $dp_{i,j,q}$ 为扫到了名字中的第 $i$ 个字符，把第 $i$ 个字符修改成 $p$，共修改了 $j$ 次。

那转移就显而易见了（下文以 $s$ 来表示初始时的名字）。只要枚举 $i$、$j$、$p$（第 $i-1$ 个字符现在被修改成了什么）、$q$ 就好了。转移方程：
1. 如果 $q\ne{s_i}$，则 $dp_{i,j,p}=\max(dp_{i,j,q},dp_{i-1,j,p}+c_{p,q})$；
2. 否则，$dp_{i,j,p}=\max(dp_{i,j,q},dp_{i-1,j-1,p}+c_{p,q})$。

只要初始化 $dp_1$ 就好了。枚举 $q$：
1. 如果 $q\ne{s_1}$，则 $dp_{1,1,q}=0$；
2. 否则，$dp_{1,0,q}=0$（不用修改）。

其他的状态都赋成负很小就好了（因为奖赏可能为负数）。

最后的答案就是 $\max_{0\le{j}\le{k},0\le{q}<26}(dp[len][j][q])$（$len$ 是名字长度）。

然后一定要注意边界情况！每次转移都要判断状态是否合法。

时间复杂度为 $O(26^2\cdot{l\cdot{k}})$。

## 代码
```
#include <bits/stdc++.h>

using namespace std;

const int N = 111, inf = -2139062144;
int n, k, c[N][N], dp[N][N][30], l;
char s[N];

inline void solve() {
	scanf("%s%d%d", s + 1, &k, &n);
	l = strlen(s + 1);
	for (int i = 1; i <= n; i++) {
		string x, y;// 为了避免读入空格、换行，建议用 string 读入
		cin >> x >> y;
		scanf("%d", &c[x[0] - 'a'][y[0] - 'a']);
	}
	memset(dp, 128, sizeof(dp));// 初始化为负很小
	for (int i = 0; i < 26; i++)// 初始化
		if (i + 'a' != s[1] && k > 0)
			dp[1][1][i] = 0;
		else
			dp[1][0][i] = 0;
	for (int i = 2; i <= l; i++) {
		int x = s[i - 1] - 'a', y = s[i] - 'a';
		dp[i][0][y] = dp[i - 1][0][x] + c[x][y];// 特殊处理 j = 0 的情况
		for (int j = 1; j <= i && j <= k; j++)// 注意！j 不能大于 i，否则就会出现 "操作次数 < 已遍历元素个数"
			for (int p = 0; p < 26; p++)
				for (int q = 0; q < 26; q++) {
					if (q == y) {
						if (dp[i - 1][j][p] > inf)// 注意判断前一个状态是否被算过
							dp[i][j][q] = max(dp[i][j][q], dp[i - 1][j][p] + c[p][q]);
					} else
						if (dp[i - 1][j - 1][p] > inf)
							dp[i][j][q] = max(dp[i][j][q], dp[i - 1][j - 1][p] + c[p][q]);
				}
	}
	int ans = inf;
	for (int j = 0; j <= k; j++)
		for (int q = 0; q < 26; q++)
			ans = max(ans, dp[l][j][q]);// 算答案
	printf("%d\n", ans);
}

int main() {
	int T = 1;
//	scanf("%d", &T);
	while (T--)
		solve();
	return 0;
}
```
~~不喜可喷，就是不要喷的太狠 qwq~~

---

### 题解 3：题解：CF73C LionAge II

- 作者：细数繁星（UID 824363）
- 发布时间：2024-09-16 10:30
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1uqt6v7r

不简单的 dp 题，祭一篇题解。

设：$f_{i,j,k}$ 表示前 $i$ 个字符，修改 $j$ 次，修改后为字母 $k$ 的最优解。

瞪眼法可以瞪出方程（下标有点多，方便观察调大了些）：

$$
\Large f_{i,j,k}=\max\limits_{0<x,y<26}\{ f_{i-1,j-[s_i\neq y],x}+C(x,y) \}
$$

初始化：第一个字符至多修改一次，因此：$f_{0,[c_0\neq x],x}=0$，$0<x<26$。除此之外，所有 $f_{i,j,k}$ 赋为一个极小的值。

答案为 $\max\limits_{0<x<26,\quad 0<i<k}\{f_{|s|,i,x}\}$。

```cpp
#include <bits/stdc++.h>
#define rty printf("Yes\n");
#define RTY printf("YES\n");
#define rtn printf("No\n");
#define RTN printf("NO\n");
#define rep(v,b,e) for(int v=b;v<=e;v++)
#define repq(v,b,e) for(int v=b;v<e;v++)
#define rrep(v,e,b) for(int v=b;v>=e;v--)
#define rrepq(v,e,b) for(int v=b;v>e;v--)
#define stg string
#define vct vector
using namespace std;

typedef long long ll;
typedef unsigned long long ull;

void solve() {
	
}
#define ll int
ll dp[106][106][128];
ll ys[128][128];

main() {
//	int t; cin >> t; while (t--) solve();
  stg s;
  int k, n;
  cin >> s >> k >> n;
  memset(ys, 0, sizeof ys);
  rep(i, 1, n) {
    char a, b;
    cin >> a >> b;
    cin >> ys[a][b];
  } 
  memset(dp, -63, sizeof dp);
  repq(i, 0, 26) 
    dp[0][(s[0] - 'a' )!= i][i] = 0;
  repq(i, 0, s.size() - 1) {
    rep(j, 0, k) {
      repq(p, 0, 26) {
        if (dp[i][j][p] > -1e9) {
          repq(q, 0, 26) {
            ll tmp = dp[i + 1][j + ((s[i + 1] - 'a') != q)][q];
            dp[i + 1][j + ((s[i + 1] - 'a') != q)][q] = max(tmp, dp[i][j][p] + ys[p + 'a'][q + 'a']);
          }
        }
      }
    }
  }
  ll ans = INT_MIN;

  rep(i, 0, k) {
    repq(j, 0, 26) {
      ans = max(ans, dp[s.size() - 1][i][j]);
    }
  }
  cout << ans;
	return 0;
}

```

[这里贴出提交记录（CF 貌似禁止公开了，这里证明一下自己做过，逃）。](https://codeforces.com/submissions/2044_space_elevator)

---

### 题解 4：题解 CF73C 【LionAge II】

- 作者：Lily_White（UID 87696）
- 发布时间：2019-11-02 11:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/gpb1rtdr

DP。

设$dp[i][j][k]$代表**处理到第$i$位，已经更换了$j$次，现在位置是$k$** 的最优解。

外层枚举$i,j$，然后枚举原先的$p$和现在的$q$。转移时，可以通过$j \to j + (s[i+1] \neq q)$来判断是不是做出了更改操作。状态转移是
$$dp[i][j+\left(s[i+1]\neq q\right)][q]=
\max(dp[i][j+\left(s[i+1]\neq q\right)][q], dp[i][j][p] + dist[p][q])$$

其中$dist[p][q]$代表$p$和$q$之间产生的权值，初始对于所有$1 \leq i \leq n, dp[0][s[0] \neq i][i]=0$，把其他的$dp$值设为$-\text{INF}$即可。

代码如下：
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long LL;
#define pb push_back
#define mp make_pair
#define lsh(i) (1 << (i))
#define lshll(i) (1LL << (i))
#define repn(i, n) for (int (i) = 1; (i) <= n; (i)++)
#define rep(i, n) for (int (i) = 0; (i) < n; (i)++)
const int INF = 0x3f3f3f3f;
const long double EPS = 1e-6;
const int N = 130, K = 30;
string s;
int k, n, m;
int d[K][K], dp[N][N][K];
int main() {
	cin >> s;
	n = s.length();
	rep(i, n) s[i] -= 'a';
	cin >> k >> m;
	repn(i, m) {
		char f, t;
		int b;
		cin >> f >> t >> b;
		d[f - 'a'][t - 'a'] = b;
	}
	memset(dp, -INF, sizeof(dp));
	rep(i, 26) dp[0][s[0] != i][i] = 0; 
	rep(i, n - 1) {
		rep(j, k + 1) {
			rep(p, 26) {
				if (dp[i][j][p] != -INF) {
					rep(q, 26) {
						dp[i + 1][j + (s[i + 1] != q)][q] = max(dp[i + 1][j + (s[i + 1] != q)][q], dp[i][j][p] + d[p][q]);
					}
				}
			}
		}
	}
	int ans = -INF;
	rep(i, k + 1)
		rep(c, 26)
			ans = max(ans, dp[n - 1][i][c]);
	cout << ans << endl;
	return 0;
}
```

---

### 题解 5：题解：CF73C LionAge II

- 作者：Clare613（UID 730276）
- 发布时间：2026-10-14 18:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lqiij6wr

编号这么小？
## 思路：
我们定义 $dp_{i,j,l}$ 表示第 $i$ 个字母为 $l$ 的对应字母时改了 $k$ 个字母。

我们认为 $c$ 表示 $l$ 的对应字母,于是有转移方程：
$$c\not=s_i,dp_{i,j,l}=\max(dp_{i-1,j-1,la}+num_{la,l},dp_{i,j,l})$$
$$c=s_i,dp_{i,j,l}=\max(dp_{i-1,j,la}+num_{la,l},dp_{i,j,l})$$

然后就完事了？
## code：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int NA=1005;
const int SA=105;
string s;
int k,n;
int num[55][55];
int dp[SA][SA][55];
signed main(){
	cin.tie(0)->sync_with_stdio(0);
	cout.tie(0)->sync_with_stdio(0);
	cin>>s>>k;
	int m=s.size();
	s=" "+s;
	cin>>n;
	for(int i=1;i<=n;i++){
		char x,y;
		cin>>x>>y;
		cin>>num[x-'a'+1][y-'a'+1]; 
	}
	memset(dp,-0x3f,sizeof dp);
	dp[1][0][s[1]-'a'+1]=0;
	for(int i=1;i<=26;i++){
		dp[1][1][i]=0;
	}
	for(int i=2;i<=m;i++){
		int c=s[i]-'a'+1;
		dp[i][0][c]=dp[i-1][0][s[i-1]-'a'+1]+num[s[i-1]-'a'+1][c];
		for(int j=1;j<=k;j++){
			for(int l=1;l<=26;l++){
				for(int la=1;la<=26;la++){
					if(l==c) dp[i][j][l]=max(dp[i-1][j][la]+num[la][l],dp[i][j][l]);
					else dp[i][j][l]=max(dp[i-1][j-1][la]+num[la][l],dp[i][j][l]);
				}
			}
		}
	}
	int ans=-1e18;
	for(int i=0;i<=k;i++){
		for(int j=1;j<=26;j++){
			ans=max(ans,dp[m][i][j]);
		}
	}
	cout<<ans;
	return 0;
} 
```

---

### 题解 6：题解：CF73C LionAge II

- 作者：lkjzyd20（UID 661638）
- 发布时间：2025-01-14 10:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1q0h1w10

令 $f(i,j,k)$ 前 $i$ 个字符中修改 $j$ 次，这一位字符为 $k$ 的最大价值，$C(x,y)$ 为题目中相邻两个字母的价值。

则有：
$$
\large f(i,j,k)_{(2\le|S|\le n,0 \le \min(|S|,i),1\le k \le 26)}=\max\{f(i-1,j-1,k_1)+C(k_1,k)\}(k \ne S_i)\\
=\max\{f(i-1,j,k_1)+C(k_1,k)\}(k = S_i)
$$
注意：最后统计答案时候，是统计每种修改多少次的可能，而不是修改 $q$ 次的 $\max$（Wa on 30）。

```cpp
#include <bits/stdc++.h>
#define int long long
#define rep(i, l, r) for (int i = l; i <= r; ++i)
#define per(i, r, l) for (int i = r; i >= l; --i)
using namespace std;

char s1[101];
int n, m;
int f[101][101][30], s[101], a[30][30];

main() {
    cin >> (s1 + 1) >> n >> m;
    int len = strlen(s1 + 1);

    rep(i, 1, len) s[i] = s1[i] - 'a' + 1;

    memset(a, 0, sizeof a);
    rep(i, 1, m) {
        char x, y;
        int z;
        cin >> x >> y >> z;
        a[x - 'a' + 1][y - 'a' + 1] = z;
    }

    memset(f, -0x3f, sizeof f);
    rep(k, 1, 26) f[1][s[1] != k][k] = 0;
    rep(i, 2, len)
        rep(j, 0, min(i, n)) 
            rep(k1, 1, 26)
                rep(k, 1, 26)
                    if (k == s[i]) 
                        f[i][j][k] = max(f[i][j][k], f[i - 1][j][k1] + a[k1][k]);
                    else if (j > 0) 
                        f[i][j][k] = max(f[i][j][k], f[i - 1][j - 1][k1] + a[k1][k]);

    int ans = LLONG_MIN;
    rep(i, 0, len)
        rep(j, 1, 26) 
            ans = max(ans, f[len][i][j]);

    cout << ans;
    return 0;
}


```

---

### 题解 7：题解：CF73C LionAge II

- 作者：大橘猫喵～（UID 1015977）
- 发布时间：2024-09-16 09:53
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4rfl1srm

思路：

$dp_{i,j,c}$ 它表示在前 $i$ 个字符中使用了 $j$ 次更改操作。

并且最后一个字符是 $c$ 的情况下所能达到的最大美丽度。

状态转移方程：

如果 $m=s[i-1]- \texttt a $：$ dp_{i,j,m}=\max\{dp_{i,j,m},dp_{i-1,j,q}+c_{q,m}\}$

如果 $m \ne s[i-1]-\texttt a$：$dp_{i,j,m}=\max\{dp_{i,j,m},dp_{i-1,j-1,q}+c_{q,m}\}$。

代码：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int c[26][26],dp[105][105][26],k,n,p,ans=INT_MIN;
string s;
char x,y;
signed main() {
	cin>>s>>k>>n;
    for(int i=1;i<=n;i++){
		cin>>x>>y>>p;
		c[x-'a'][y-'a']=p;
	}
	for(int i=1;i<=s.size();i++)
		for(int m=0;m<26;m++) dp[i][0][m]=-1e9;
	dp[1][0][s[0]-'a']=0;
	for(int i=2;i<=s.size();i++)
		for(int j=0;j<=k;j++)
			for(int m=0;m<26;m++)
				if(m==s[i-1]-'a')
					for(int q=0;q<26;q++) dp[i][j][m]=max(dp[i][j][m],dp[i-1][j][q]+c[q][m]);	
				else if(j)
					for(int q=0;q<26;q++) dp[i][j][m]=max(dp[i][j][m],dp[i-1][j-1][q]+c[q][m]);
    for(int m=0;m<26;m++) ans=max(ans,dp[s.size()][k][m]);
    cout<<ans<<endl;
    return 0;
}
```

---

### 题解 8：题解 CF73C 【LionAge II】

- 作者：__Hacheylight__（UID 54900）
- 发布时间：2019-07-12 09:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v6ynln9i

非常沙雕的 $dp$

$dp[i][j][k]$ 表示处理到位置 $i$, 还剩下 $j$ 次机会, 上一位填写的是 $k$

如果不改： $dp[i][j][k]+val(k,s[i+1])\rightarrow dp[i+1][j][s[i+1]]$

如果改，枚举当前位置填的字符 $c$

$dp[i][j][k]+val(k,c)\rightarrow dp[i+1][j-1][c]$

$dp[0][k][26]=0$

我写了记忆化搜索

```cpp
string s ;
int dp[7 * N][N][30] ;
int val[30][30] ;
int n, k ;

int solve(int i, int rem, int pre) {
	if (rem < 0) return -iinf ;
	if (!s[i]) return 0 ;
	int& ans = dp[i][rem][pre] ;
	if (~ans) return ans ;
	ans = solve(i + 1, rem, s[i] - 'a') + val[pre][s[i] - 'a'] ;
	rep(j, 0, 25) chmax(ans, solve(i + 1, rem - 1, j) + val[pre][j]) ;
	return ans ;
}

signed main() {
	cin >> s >> k >> n ;
	while (n--) {
		char a, b ; int c ;
		cin >> a >> b >> c ;
		val[a - 'a'][b - 'a'] = c ;
	}
	ass(dp, -1) ;
	printf("%d\n", solve(0, k, 26)) ;
	return 0 ;
}

```

---

