# AT_abc420_f [ABC420F] kirinuki

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, cdq 分治, 前缀和, 差分, 单调栈
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc420_f

## 题目描述

给定一个 $N \times M$ 的网格。每个格子中包含 `.` 或 `#`。  
关于每个格子的符号信息由 $N$ 个字符串 $S_1,S_2,\dots,S_N$ 给出，其中 $S_i$ 的第 $j$ 个字符表示从上往下第 $i$ 行、从左往右第 $j$ 列的格子中写的符号。  
请你计算有多少个至多包含 $K$ 个格子的矩形区域，且该区域内所有格子均为 `.`。

形式化地，计算满足以下条件的整数四元组 $(l_x,r_x,l_y,r_y)$ 的个数：

- $1 \le l_x \le r_x \le N$
- $1 \le l_y \le r_y \le M$
- $(r_x-l_x+1) \times (r_y-l_y+1) \le K$
- 对于所有满足 $l_x \le i \le r_x$ 且 $l_y \le j \le r_y$ 的整数对 $(i,j)$，第 $i$ 行第 $j$ 列的格子中为 `.`。

## 输入格式

输入按如下格式从标准输入给出：

> $N$ $M$ $K$  
> $S_1$  
> $S_2$  
> $\vdots$  
> $S_N$

## 输出格式

输出满足条件的矩形区域的个数。

## 样例

### 样例输入 #1

```text
3 3 4
#..
...
..#
```

### 样例输出 #1

```text
19
```

### 样例输入 #2

```text
7 5 35
.....
.....
.....
.....
.....
.....
.....
```

### 样例输出 #2

```text
420
```

### 样例输入 #3

```text
10 9 25
#.....#..
....#....
.......#.
.........
.......#.
.#.......
.........
#........
........#
.#.....#.
```

### 样例输出 #3

```text
984
```

## 提示

## 样例解释 1

需要计数的 $19$ 个矩形区域如下：

- 由 $(l_x,r_x,l_y,r_y) = (1,2,2,3)$ 表示的矩形区域
- 由 $(l_x,r_x,l_y,r_y) = (2,3,1,2)$ 表示的矩形区域
- 由 $(l_x,r_x,l_y,r_y) = (2,2,1,3)$ 表示的矩形区域
- 由 $(l_x,r_x,l_y,r_y) = (1,3,2,2)$ 表示的矩形区域
- $4$ 个仅包含 `.` 的 $1$ 行 $2$ 列的矩形区域
- $4$ 个仅包含 `.` 的 $2$ 行 $1$ 列的矩形区域
- $7$ 个仅包含 `.` 的 $1$ 行 $1$ 列的矩形区域

## 数据范围

- $N$、$M$、$K$ 均为整数。
- $1 \le N, M \le 5 \times 10^5$
- $1 \le N \times M \le 5 \times 10^6$
- $1 \le K \le N \times M$
- $S_i$ 是长度为 $M$ 的、仅包含 `.` 和 `#` 的字符串。

由 ChatGPT 4.1 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：[ABC420F] kirinuki 解题报告

- 作者：Chenhaoxuan（UID 493766）
- 发布时间：2025-08-25 14:54
- 点赞：18
- 原文链接：https://www.luogu.com.cn/article/fcop4pq3

简要题意：给定一个大小为 $n\times m$ 的 01 矩阵，求其中有多少个面积 $\le k$ 的全 0 子矩阵。

---

前置知识：[P1950 长方形](https://www.luogu.com.cn/problem/P1950)。

在求解上面的问题时，对于第 $i$ 行的第 $j$ 个位置，设其上方的 0 的高度为 $h_j$。使用单调栈求出该位置左侧第一个高度 **严格小于** $h_j$ 的位置，记为 $l_j$；求出该位置右侧第一个高度 **小于等于** $h_j$ 的位置，记为 $r_j$。

如果不考虑面积 $\le k$ 的限制，显然这样的矩形个数有 $(j-l_j)(r_j-j)h_j$ 个。

在加上面积 $\le k$ 的限制之后，我们可以得到如下做法：

- 设 $x=j-l_j,y=r_j-j$。不妨 $x<y$，反之同理。

- 刻画 **不考虑面积 $\le k$**，并固定高度 $h=h_j$ 时，矩形的 **宽为 $w$ 的方案数**，有如下的分段函数：

  - $$
    f(h,w)=\begin{cases}w,&w\in [1,x)\\x,&w\in[x,y)\\ x+y-w,&w\in[y,x+y)\\0,&w\ge x+y\end{cases}
    $$

- 不难发现上式是一个可以二阶差分的式子。于是我们可以反推出矩形宽度为 $w$ 时的方案数。

- 加入高度条件，容易发现高度更大的必然满足高度较小的要求，即对于 $h\text{ from }n-1 \text{ to } 1$，令 $f(h,w)\gets f(h,w)+f(h+1,w)$。这样就求出了在高度为 $h$ 时，宽度为 $w$ 的矩形个数。

- 最后统计答案时，如果 $h\times w\le k$，那么将这种情况计入答案。

时间复杂度 $\mathcal O(nm)$。

```c++
#include <iostream>
#include <vector>
#include <stack>
using namespace std;
const int maxn = 5e5 + 10;
int n, m, k, h[maxn], r[maxn];
vector<int> a[maxn];
vector<long long> dp[maxn];
stack<int> stk;
long long ans = 0;
int main() {
	scanf("%d%d%d", &n, &m, &k);
	for (int i = 1; i <= n; i++) {
		a[i].resize(m + 2);
		dp[i].resize(m + 3);
		for (int j = 1; j <= m; j++) {
			char c = getchar();
			while (c != '#' && c != '.') c = getchar();
			if (c == '#') a[i][j] = 1;
			else a[i][j] = 0;
		}
	}
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            if (j <= m) {
                if (a[i][j] == 0) h[j]++;
                else h[j] = 0;
            } 
        }
    	for (int j = m; j >= 1; j--) {
    		while (!stk.empty() && h[stk.top()] > h[j]) stk.pop();
			r[j] = stk.empty() ? m + 1 : stk.top(); stk.push(j);
		}
    	while (stk.size()) stk.pop();
        for (int j = 1; j <= m; j++) {
            while (!stk.empty() && h[stk.top()] >= h[j]) stk.pop();
            int l = stk.empty() ? 0 : stk.top();
            // [l] ... j ... [r]，不妨 r-j >= j-l
			// 1:+1  2:+2  ... j-l+1:+(j-l+1)  j-l+2:+(j-l+1) ... 
			// r-j+1:+(j-l+1)  r-j+2:+(j-l) ... r-l+1:+1 r-l+2:0 r-l+3:0
			// 差分后：    011...110 0...00-1-1...-1-100 
			// 再次差分后：010...00-10...00-1 0... 0 010
			if (h[j]) {
				int x = j - l, y = r[j] - j; if (x > y) swap(x, y);
	        	dp[h[j]][1]++; dp[h[j]][x + 1]--;
	        	dp[h[j]][y + 1]--; dp[h[j]][x + y + 1]++;	
			}
        	stk.push(j);
        }
        while (stk.size()) stk.pop();
    }
    for (int i = n; i >= 1; i--) {
    	for (int j = 1; j <= m; j++) dp[i][j] += dp[i][j - 1];
    	for (int j = 1; j <= m; j++) dp[i][j] += dp[i][j - 1];
    	for (int j = 1; j <= m; j++) {
			if (i != n) dp[i][j] += dp[i + 1][j];
    		if (i * j <= k) ans += dp[i][j];
		}
	}
    printf("%lld", ans);
	return 0;
}
```

---

### 题解 2：题解：AT_abc420_f [ABC420F] kirinuki

- 作者：Timmylyx（UID 750943）
- 发布时间：2025-08-25 22:22
- 点赞：15
- 原文链接：https://www.luogu.com.cn/article/og4kduni

大喵喵题。

## 一、题意

给定 $n\times m$ 的 $01$ 矩阵，求面积不超过 $k$ 的全零子矩阵的数量，$n\times m\le 5\times 10^6$。

临近 CSP，本蒟蒻将一档一档时间复杂度讲解这道题目。

## 二、算法一

我会暴力！

直接枚举上下左右边界，前缀和判断，时间复杂度 $\operatorname{O}(n^2m^2)$，肯定 T 飞，本蒟蒻没写（想必大家都会吧）。

## 三、算法二

我会贡献计算！

我们可以枚举上下边界 $u,d$，然后将每一列 $d-u+1$ 个数缩成一个数（把它们加起来），然后我们对于每个位置，维护其前方的最长连续全零子序列长度 $len$，然后这次贡献就是 $\min(len,\lfloor \frac{k}{d-u+1}\rfloor)$ 了。时间复杂度 $\operatorname{O}(n^2m)$。最坏情况是 $n$ 达到最大，仍然 T 飞。

## 四、算法三

我会根号分治！

发现如果 $n\le \sqrt{nm}$，则如上算法优秀，否则，我们直接旋转矩阵即可，时间复杂度 $\operatorname{O}(nm\sqrt{nm})$。如果良心出题人把 $nm$ 的最大值设为 $5\times 10^5$ 就过了，如今仍然 T 飞。[算法三的提交记录](http://atcoder.jp/contests/abc420/submissions/68777537)。

## 五、算法四

我会并查集和线段树！

我们考虑仍然枚举上下边界，这一步是 $\operatorname{O}(nm)$ 的。

然后我们考虑我们能否动态维护我们之前枚举一列的过程，首先我们都倒着枚举上下边界，然后对于每一列，可以算出这一列比上边界低的 $1$ 中，最靠上的那个，假设它在第 $h$ 行，则当我们的下边界枚举到 $h-1$ 时，这个位置从不可用变为可用。

动态联通块就是经典的并查集问题啦，我们用并查集维护连通块大小，那么对于一个大小为 $sz$ 的连通块，我们相当于产生了一个 $sz\times sz$ 的三角阵，然后我们贡献对 $mx$ 取最小值相当于我们截取前 $mx$ 行，数其中点的数量。

我们可以使用线段树维护这个三角阵每一行的点数，然后区间求和。对于维护每一行，我们先把他视作方阵，然后我们再减去一个倒三角（第 $i$ 行有 $i$ 个点）即可。

虽然说我们成功的把时间复杂度降到了 $\operatorname{O}(nm\log nm)$，但线段树常数巨大无比，仍然会 T，但大部分都 AC 了。[算法四的提交记录](https://atcoder.jp/contests/abc420/submissions/68805150)
## 六、算法五

我会树状数组！

由于线段树的巨大常数 ~~和紧迫的时间限制~~，我们不得不请出树状数组上阵。

我们观察上面代码里的结构体 Seg，我们只需要将其用树状数组实现即可。

树状数组必要维护前缀和，当我们对前缀 $[1,x]$ 全体加 $y$ 时，$1$ 的前缀和加了一个 $y$，$2$ 加了两个，$i$ 加了 $i$ 个……到了 $x+1$ 之后我们就只加 $xy$ 了。

当我们对区间 $[1,x]$ 中第 $i$ 个数加 $y\times i$ 时，我们 $1$ 的前缀和加了一个 $y$，$2$ 加了三个，$i$ 加了 $1+2+\dots+i=\frac{i(i+1)}{2}$ 个 $y$……到了 $x+1$ 以后我们就只加 $\frac{x(x+1)y}{2}$ 了。

我们把贡献拆成多少个 $1$，多少个 $i$ 和多少个 $\frac{i(i+1)}{2}$，然后用差分维护每次区间加，然后单点查前缀和即可。

时间复杂度 $\operatorname{O}(nm\log nm)$，常数相对于算法四减少了很多（实测快三倍）

**需要火车头、inline 等优化**，然后我们可以特殊处理差分数组的第一个位置（它经常改动），并手动 $\operatorname{O}(1)$ 维护它，这样能少大约 $\frac{1}{3}$ 的常数。[算法五的 AC 记录](https://atcoder.jp/contests/abc420/submissions/68806041)

## 七、后记

个人认为这道题目还是比较有趣的一道题，比这次套路 G 题有趣也困难很多。

本题解虽然比官方解法多一个 $\log$，但只用到了普及算法（并查集、树状数组）和较为明显的贡献计算、根号分治思想，而且实现难度不高。[官解传送门](https://atcoder.jp/contests/abc420/editorial/13747)

---

### 题解 3：题解：AT_abc420_f [ABC420F] kirinuki

- 作者：_32_qwq（UID 556362）
- 发布时间：2025-08-25 18:51
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/0gb89nu3

先预处理出每个位置可以向上延长几个，记作 $a_{i,j}$。

注意到 $\lfloor\dfrac{k}{i}\rfloor$ 一共只有 $\sqrt k$ 种，于是考虑按照 $a$ 从大往小加入，然后你就知道连着的横的最多有 $\lfloor\dfrac{k}{a_{i,j}}\rfloor$ 个，然后每次这个值变化的时候重构每种长度连续段的贡献，每次加入的时候维护连续段的长度和每种长度的出现次数即可。

时间复杂度 $O(nm+m\sqrt k)$，你会发现其实就是 $O(nm+\min\{n,m\}\sqrt{k})=O(nm)$。

::::info[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define inf 0x3f3f3f3f3f3f3f3fLL
#define double long double 
#define eps 1e-8
#define endl '\n'
using namespace std;
const int N=5e5+5;
int n,m,k,ans,res,f[N],cnt[N];
vector<int> a[N],l[N],r[N];
vector<char> c[N];
vector<bool> b[N];
vector<pair<int,int> > v[N];
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n>>m>>k;
	if(n>m){
		for(int i=1;i<=n;++i) a[i].resize(m+1),b[i].resize(m+1),c[i].resize(m+1),l[i].resize(m+1),r[i].resize(m+1);
		for(int i=1;i<=n;++i) for(int j=1;j<=m;++j) cin>>c[i][j];
	} else{
		for(int i=1;i<=m;++i) a[i].resize(n+1),b[i].resize(n+1),c[i].resize(n+1),l[i].resize(n+1),r[i].resize(n+1);
		for(int i=1;i<=n;++i) for(int j=1;j<=m;++j) cin>>c[j][i];
		swap(n,m);
	}
	for(int i=1;i<=n;++i) for(int j=1;j<=m;++j){
		if(c[i][j]=='#') a[i][j]=0;
		else{
			a[i][j]=1;
			if(i>1) a[i][j]+=a[i-1][j];
		}
		v[a[i][j]].emplace_back(make_pair(i,j));
	}
	for(int i=n;i;--i){
		if(i==n||k/i!=k/(i+1)){
			for(int j=1;j<=m;++j)
				if(j<=k/i) f[j]=j*(j+1)/2;
				else f[j]=j*(k/i)-(k/i)*(k/i+1)/2+(k/i);
			res=0;
			for(int j=1;j<=m;++j) res+=cnt[j]*f[j];
		}
		for(auto p:v[i]){
			int x=p.first,y=p.second;
			if((y>1&&b[x][y-1])&&(y<m&&b[x][y+1])){
				res-=f[(y-1)-l[x][y-1]+1]+f[r[x][y+1]-(y+1)+1],--cnt[(y-1)-l[x][y-1]+1],--cnt[r[x][y+1]-(y+1)+1];
				r[x][l[x][y-1]]=r[x][y+1],l[x][r[x][y+1]]=l[x][y-1];
				res+=f[r[x][y+1]-l[x][y-1]+1],++cnt[r[x][y+1]-l[x][y-1]+1];
			} else if(y>1&&b[x][y-1]){
				res-=f[(y-1)-l[x][y-1]+1],--cnt[(y-1)-l[x][y-1]+1];
				r[x][l[x][y-1]]=y,l[x][y]=l[x][y-1];
				res+=f[y-l[x][y-1]+1],++cnt[y-l[x][y-1]+1];
			} else if(y<m&&b[x][y+1]){
				res-=f[r[x][y+1]-(y+1)+1],--cnt[r[x][y+1]-(y+1)+1];
				l[x][r[x][y+1]]=y,r[x][y]=r[x][y+1];
				res+=f[r[x][y+1]-y+1],++cnt[r[x][y+1]-y+1];
			} else{
				res+=f[1],++cnt[1];
				l[x][y]=r[x][y]=y;
			}
			b[x][y]=1;
		}
		ans+=res;
	}
	cout<<ans<<endl;
	return 0;
}
```
::::

---

### 题解 4：题解：AT_abc420_f [ABC420F] kirinuki

- 作者：CJ_Fu（UID 539344）
- 发布时间：2025-08-25 20:12
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/gc8lwdcw

题意就是求面积小于等于 $K$ 且全为 `.` 的矩形数量。

面积小于等于 $K$ 这个限制正常很不好处理。考虑分治。

假设现在处理到的矩形为 $(l_x,r_x,l_y,r_y)$，在矩形较长的那边取中点划分成两个矩形 $(l_x,r_x,l_y,mid),(l_x,r_x,mid+1,r_y)$（这里假设 $y$ 方向是长边），递归求解。  

类似一维分治，考虑统计跨过 $mid$ 这条线的答案。

先悬线法找出从这条线出发左右两边最远延伸距离 $L_y,R_y$，然后枚举两个端点 $l_x\le i\le j\le r_x$ 来限制矩形的高，这样就化为一维问题：左边有 $\min_{k=i}^j\{L_k\}$ 个格子，右边有 $\min_{k=i}^j\{R_k\}$ 个格子，求长度不超过 $\frac{K}{j-i+1}$ 的跨过线的区间个数。这个随便推推就可以 $O(1)$ 求。

考虑分析时间复杂度：悬线的过程复杂度是矩形大小，枚举端点是在短边进行的，也不会超过矩形大小，两维坐标都会递归对数次。所以复杂度是 $O(nm(\log n+\log m))$ 的，随便过。

代码特好写，输入可以用 string 规避动态数组。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int maxn=5e5+7;
const int N=5e5;
const int mod=998244353;
const int inf=0x3f3f3f3f;
int n,m,k,l[maxn],r[maxn];
string s[maxn];
int calc(int L,int R,int K){ // O(1) 算贡献
    int lm=min(L,K-1),rm=max(0ll,min(lm,K-R)); 
    return R*rm+(lm-rm)*K-lm*(lm+1)/2+rm*(rm+1)/2;
}
int cdq(int xl,int xr,int yl,int yr){
    if(xl==xr&&yl==yr) return s[xl][yl]=='.';
    if(xr-xl>yr-yl){
        int mid=(xl+xr)>>1;
        for(int i=yl;i<=yr;i++){ l[i]=r[i]=0;
            for(int j=mid;j>=xl&&s[j][i]=='.';j--) l[i]++;
            for(int j=mid+1;j<=xr&&s[j][i]=='.';j++) r[i]++;
        }
        int res=0;
        for(int i=yl;i<=yr;i++){
            int lmx=inf,rmx=inf;
            for(int j=i;j<=yr;j++){
                lmx=min(lmx,l[j]); rmx=min(rmx,r[j]);
                res+=calc(lmx,rmx,k/(j-i+1));
            }
        }
        return res+cdq(xl,mid,yl,yr)+cdq(mid+1,xr,yl,yr);
    }else{
        int mid=(yl+yr)>>1;
        for(int i=xl;i<=xr;i++){ l[i]=r[i]=0;
            for(int j=mid;j>=yl&&s[i][j]=='.';j--) l[i]++;
            for(int j=mid+1;j<=yr&&s[i][j]=='.';j++) r[i]++;
        }
        int res=0;
        for(int i=xl;i<=xr;i++){
            int lmx=inf,rmx=inf;
            for(int j=i;j<=xr;j++){
                lmx=min(lmx,l[j]); rmx=min(rmx,r[j]);
                res+=calc(lmx,rmx,k/(j-i+1));
            }
        }
        return res+cdq(xl,xr,yl,mid)+cdq(xl,xr,mid+1,yr);
    }
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0); cout.tie(0);
    cin>>n>>m>>k; 
    for(int i=1;i<=n;i++) cin>>s[i];
    cout<<cdq(1,n,0,m-1);
    return 0;
}
```

---

### 题解 5：ABC420F

- 作者：Segment_Treap（UID 1072900）
- 发布时间：2025-08-25 12:20
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/f5gtwf86

给定一个 $n \times m$ 的网格，每个格子包含字符 `.` 或 `#`。  
求有多少个由最多 $k$ 个格子组成的矩形区域，满足区域内所有格子均为 `.`？

形式化地说，统计满足以下条件的四元组 $(l_x, r_x, l_y, r_y)$ 个数：
-   $1 \le l_x \le r_x \le n$
-   $1 \le l_y \le r_y \le m$
-   $(r_x - l_x + 1) \times (r_y - l_y + 1) \le k$
-   对于所有满足 $l_x \le i \le r_x$ 和 $l_y \le j \le r_y$ 的整数对 $(i,j)$，第 $i$ 行第 $j$ 列的格子必须为 `.`。

$1 \le n,m \le 5 \times 10^5$, $1 \le k \le n \times m \le 5 \times 10^6$

::::info[Hint 1]
可以发现，这题和 [ABC410F](https://atcoder.jp/contests/abc410/tasks/abc410_f) 有点像，都可以固定起始行 $l$，从小到大枚举结尾行 $r$，枚举的同时维护信息，并通过信息计算满足条件的情况数。
::::
::::info[Hint 2]
固定 $l$ 和 $r$ 后，满足条件的情况数只和从 $l$ 行到 $r$ 行都是 `.` 的列组成的连续段长度有关，可以用数据结构维护。
::::
::::success[Solution]{open}
> 可以发现，这题和 [ABC410F](https://atcoder.jp/contests/abc410/tasks/abc410_f) 有点像，都可以固定起始行 $l$，从小到大枚举结尾行 $r$，枚举的同时维护信息，并通过信息计算满足条件的情况数。

可以发现直接枚举 $l$ 和 $r$ 时间复杂度是 $O(n^2)$，一定会 TLE。

但可以注意到 $\min(n, m) \le \sqrt{n \times m}$，因此如果 $n \ge m$，可以把地图旋转 $90$ 度，这样就保证了 $n \le \sqrt{n \times m}$，$n^2 \le n \times m$，直接枚举不会爆。

> 固定 $l$ 和 $r$ 后，满足条件的情况数只和从 $l$ 行到 $r$ 行都是 `.` 的列组成的连续段长度有关，可以用数据结构维护。

维护连续段其实非常简单。$nxt_{i,j}$ 表示对于第 $j$ 列，$i$ 行之后的第一个 `#` 在哪一行（包括 $i$ 行本身）。固定 $l$ 之后，第 $i$ 列会在哪一个 $r$ 变成 `#` 就等于 $nxt_{l,i}$，然后用一个 set 维护哪些列有 `#`，这样在 set 上二分一下，就可以把一个连续段分成两个两个新连续段。

固定了 $l$ 和 $r$，就固定了纵向长度，容易求出横向最大长度 $mx = \lfloor \frac{k}{r - l + 1} \rfloor$。

接下来考虑连续段长度 $len$ 对答案的影响：
- $len \le mx$，可以随便选，答案等于 $\frac{len \times (len + 1)}{2}$。
- $len > mx$，若选的段长度是 $x$，有 $len - x + 1$ 种选法，故答案等于 $len \times mx - \frac{mx \times (mx - 1)}{2}$。

可以发现上面的两种情况可以用三个树状数组维护，一个记连续段的数量；一个记连续段 $len$ 的和，一个记连续段 $\frac{len \times (len + 1)}{2}$ 的和。

时间复杂度等于 $O((修改次数 + 查询次数) \times \log_2{\max(n, m)})$，即 $O((n \times m + \min(n, m)^2) \times \log_2{\max(n, m)})$。
::::

::::warning[Warning]
使用本题解做法需要大力卡常。
::::
::::success[Code]
```cpp
#include <bits/stdc++.h>
#pragma GCC target("avx")
#pragma GCC optimize("Ofast")
#pragma GCC optimize("no-stack-protector")
using namespace std;
namespace FastIO{
#ifdef ONLINE_JUDGE
	char IN[(1<<20)],(*inS)=IN,(*inT)=IN;
	#define getchar() (inS==inT&&(inT=(inS=IN)+fread(IN,1,1<<20,stdin),inS==inT)?EOF:(*(inS++)))
	char OUT[(1<<20)],(*outS)=OUT;
	#define putchar(x) (outS-OUT==(1<<20)?fwrite(OUT,1,(1<<20),stdout),outS=OUT,0:0,(*(outS++))=x)
	struct Writer{ ~Writer(){ fwrite(OUT,1,outS-OUT,stdout); } }writer;
#endif
	template <typename type> inline void read(type &num){
		type base; char ch=0; num=0;
		for(;ch<'0'||ch>'9';ch=getchar()) base=(ch=='-')?-1:1;
		for(;'0'<=ch&&ch<='9';ch=getchar()) num=num*10+(ch^48);
		num=num*base;
	}
	template <typename type> inline void write(type num){
		if(num<0) num=(-num),putchar('-');
		int top=0,stk[35];
		do stk[top++]=num%10,num/=10; while(num);
		while(top) putchar((stk[--top]^48));
	}

	template <typename type,typename... Args> inline void read(type &x,Args&... args){ read(x),read(args...); }
	template <typename type,typename... Args> inline void write(type x,Args... args){ write(x,' '),write(args...); }
}
using namespace FastIO;
template <typename Info> struct FenwickTree{
	int size;
	vector<Info> num,sum;
	FenwickTree(){ (*this)=FenwickTree(vector<Info>(0,Info())); }
	FenwickTree(int siz){ (*this)=FenwickTree(vector<Info>(siz,Info())); }
	FenwickTree(int siz,Info val){ (*this)=FenwickTree(vector<Info>(siz,val)); }
	FenwickTree(vector<Info> vec){
		size=(int)vec.size(),num.resize(size+1,Info()),sum.resize(size+1,Info());
		for(int i=0;i<=size-1;i++) modify(i+1,vec[i]);
	}
	void resize(int siz){ (*this)=FenwickTree(vector<Info>(siz,Info())); }
	void resize(int siz,Info val){ (*this)=FenwickTree(vector<Info>(siz,val)); }
	void update(int pos,Info val){ for(num[pos]+=val;pos<=size;pos+=(pos&(-pos))) sum[pos]+=val; }
	void modify(int pos,Info val){ update(pos,val-num[pos]); }
	Info query(int pos){ Info res=Info(); for(;pos;pos-=(pos&(-pos))) res+=sum[pos]; return res; }
	Info query(int l,int r){ return query(r)-query(l-1); }
};
int n,m,k;
long long ans;
vector<int> lst;
vector<vector<int>> nxt,del;
vector<vector<char>> s;
FenwickTree<int> tree1,tree3;
FenwickTree<long long> tree2;
set<int> st;
long long squ(int val){
	return 1ll*val*(val+1)/2;
}
int main(){
	scanf("%d%d%d",&n,&m,&k);
	lst=vector<int>(m+1,0);
	s=vector<vector<char>>(n+1,vector<char>(m+1));
	for(int i=1;i<=n;i++){
		char c=getchar();
		while(c!='.'&&c!='#')
			c=getchar();
		for(int j=1;j<=m;j++)
			s[i][j]=c,c=getchar();
		for(int j=1;j<=m;j++)
			if(s[i][j]=='#') lst[j]=i;
	}
	if(n>m){
		vector<vector<char>> t(m+1,vector<char>(n+1));
		for(int i=1;i<=n;i++)
			for(int j=1;j<=m;j++)
				t[m-j+1][i]=s[i][j];
		swap(n,m),s=t;
	}
	// for(int i=1;i<=n;i++){
	// 	for(int j=1;j<=m;j++)
	// 		printf("%c",s[i][j]);
	// 	printf("\n");
	// }
	del=vector<vector<int>>(n+1);
	nxt=vector<vector<int>>(n+1,vector<int>(m+1));
	for(int i=n;i>=1;i--)
		for(int j=1;j<=m;j++){
			if(i==n) nxt[i][j]=(s[i][j]=='#'?i:n+1); 
			else nxt[i][j]=(s[i][j]=='#'?i:nxt[i+1][j]);
		}
	for(int l=1;l<=n;l++){
		for(int r=l;r<=n;r++)
			del[r].clear();
		tree1.resize(m);
		tree3.resize(m);
		tree2.resize(m);
		st.clear();
		st.insert(0);
		st.insert(m+1);
		for(int i=1;i<=m;i++)
			if(nxt[l][i]!=n+1)
				del[nxt[l][i]].push_back(i);
		tree1.update(m,1);
		tree3.update(m,m);
		tree2.update(m,squ(m));
		for(int r=l;r<=n;r++){
			if(r-l+1>k) continue;
			for(auto i:del[r]){
				int nxt=(*st.lower_bound(i));
				int prv=(*prev(st.lower_bound(i)));
				tree1.update(nxt-prv-1,-1);
				tree3.update(nxt-prv-1,(-(nxt-prv-1)));
				tree2.update(nxt-prv-1,(-squ(nxt-prv-1)));
				st.insert(i);
				if(prv!=i-1){
					tree1.update(i-prv-1,1);
					tree3.update(i-prv-1,i-prv-1);
					tree2.update(i-prv-1,squ(i-prv-1));
				}
				if(nxt!=i+1){
					tree1.update(nxt-i-1,1);
					tree3.update(nxt-i-1,nxt-i-1);
					tree2.update(nxt-i-1,squ(nxt-i-1));
				}				
			}
			int mx=min(k/(r-l+1),m);
			ans+=tree2.query(mx);
			// printf("%d,%lld,",mx,ans);
			ans+=1ll*mx*tree3.query(mx+1,m);
			int cnt=tree1.query(mx+1,m);
			ans-=1ll*cnt*(mx-1)*mx/2;
			// printf("%lld ",ans);
		}
		// printf("\n");
	}
	printf("%lld",ans);
}
```
::::

---

### 题解 6：题解：AT_abc420_f [ABC420F] kirinuki

- 作者：Risen_Wind（UID 427045）
- 发布时间：2025-08-25 20:55
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/1u4v0hiz

奈何本人太菜了，考试时没做出来，最后还是比赛完了才改出来的。

这道题题解给的方法是笛卡尔树，但本人没学过，于是我先写了个暴力：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,m,k,ans;
signed main()
{
    cin>>n>>m>>k;
    vector<string>g(n+6);
    for(int i=0;i<n;i++) cin>>g[i];
    vector<vector<int>>s(n+6,vector<int>(m+6,0));
    for(int i=1;i<=n;i++) for(int j=1;j<=m;j++) s[i][j]=s[i-1][j]+s[i][j-1]-s[i-1][j-1]+(g[i-1][j-1]=='.');
    for(int i=1;i<=n;i++)
    {
        for(int j=1;j<=m;j++)
        {
            if(g[i-1][j-1]!='.') continue;
            int h=min(k,n-i+1);
            for(int p=1;p<=h;p++)
            {
                int w=k/p;
                if(w<=0) break;
                w=min(w,m-j+1);
                int x=i+p-1,y=j+w-1;
                int tot=s[x][y]-s[i-1][y]-s[x][j-1]+s[i-1][j-1];
                if(tot==p*w) ans+=w;
                else
                {
                    int l=1,r=w,mid,sum=0;
                    while(l<=r)
                    {
                        mid=l+r>>1;
                        int yy=j+mid-1;
                        int tott=s[x][yy]-s[i-1][yy]-s[x][j-1]+s[i-1][j-1];
                        if(tott==p*mid)
                        {
                            sum=mid;
                            l=mid+1;
                        }
                        else r=mid-1;
                    }
                    ans+=sum;
                }
            }
        }
    }
    cout<<ans;
    return 0;
}
```

不出意外的 TLE 了……

这份代码的逻辑很简单：就是枚举左上角的坐标，然后枚举矩阵高度，以此算出矩阵最大宽度，然后再二分找到满足条件的最大宽度（也就是矩阵里全是 `.`），总体时间复杂度都可以达到 $O(N^2M\log_2M)$ 了。

我开始思考有没有一种办法能在高度固定的情况下只确定它的宽度以此来算出当前的答案呢？要想实现它，我们肯定需要预处理什么东西。

仔细一想不难发现：我们要预处理的东西就是一个宽为 $i$、高为 $j$ 的子矩阵的合法方案数。因此我们设 `cnt[i][j]` 表示在宽度为 $i$、高度为 $j$ 的情况下的合法方案数，那么初始化可以这么写：

$$cnt_{i,j}=\begin{cases}1&i\times j\le k\\0&i\times j\gt k\end{cases}$$

然后我们先横向转移：首先它肯定能通过 `cnt[i][j-1]` 转移过来，那第 $j$ 列怎么算？画个图容易看出：答案是 `cnt[i][j-1]-cnt[i][j-2]`。

![](https://cdn.luogu.com.cn/upload/image_hosting/xpvvfzxv.png)

（有点混乱，将就看一下吧）。

然后再横向转移：这下就很简单了，就是一个前缀和统计：`cnt[i][j]+=cnt[i-1][j]`。

现在解决一个新问题：既然我们已经把枚举高的循环去掉了，那二分宽的怎么办？如果我们再枚举宽，那时间复杂度就会到 $O(NM^2)$，明显还是超时。

这里我们可以用单调栈来优化（因为单调栈主要解决的就是找前面大于某个数的第一个数这类问题），我们可以找到前面大于等于它的高的最后一个数，然后记录下来，再找到右边大于它的高的最后一个数并记录下来。

这里解释一下为什么左边是大于等于，而右边是大于，这是因为左边本身就能延伸到那么远，而右边虽然能延伸到那么远，但这样就会跟后面的统计重复，如果要改就会更复杂，因此还不如不算最后那一块。

然后我们就可以统计答案了。这里我们需要重新思考一下计算的方法，如果直接把范围内的所有情况加起来，肯定会有算重复的，因此我们需要改成这样：将第 $j$ 列作为中心，本次统计的答案都是从第 $j$ 列出发，算第 $j$ 列能搭配的总方案数。这样就能保证每一列只被统计过一次，总的每一种答案也只被统计过一次。

最后解决一个小问题：这个高度究竟是多少？很简单啦，高度就是从当前点往上能延伸到的最远的 `.` 与这个点的距离，因为 `cnt` 里面都把所有情况统计过了，你直接按最大的算就对了。

代码（实测 354ms）：

```cpp
#include<bits/stdc++.h>
#define int long long
#define code using
#define by namespace
#define plh std
code by plh;
int n,m,k,ans;
signed main()
{
	cin>>n>>m>>k;
	vector<vector<char>>mp(n+6,vector<char>(m+6,' '));
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=m;j++)
		{
			cin>>mp[i][j];
		}
	}
	vector<vector<int>>h(n+6,vector<int>(m+6,0));
	vector<vector<int>>cnt(n+6,vector<int>(m+6,0));
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=m;j++)
		{
			if(i*j<=k)
			{
				cnt[i][j]++;//初始化
			}
		}
	}
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=m;j++)
		{
			cnt[i][j]+=cnt[i][j-1]*2;
			if(j>1)
			{
				cnt[i][j]-=cnt[i][j-2];
			}
		}
	}
	for(int i=1;i<=n;i++)//cnt 计数
	{
		for(int j=1;j<=m;j++)
		{
			cnt[i][j]+=cnt[i-1][j];
		}
	}
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=m;j++)
		{
			h[i][j]=h[i-1][j]+(mp[i][j]=='.');//求最大高度
			if(mp[i][j]!='.')
			{
				h[i][j]=0;
			}
		}
	}
	vector<int>st(m+6);
	int top=0;
	for(int i=1;i<=n;i++)
	{
		vector<int>l(m+6,0),r(m+6,0);
		for(int j=1;j<=m;j++)
		{
			while(top&&h[i][j]<=h[i][st[top]])//单调栈
			{
				r[st[top--]]=j-1;
			}
			l[j]=st[top]+1;
			st[++top]=j;
		}
		while(top)
		{
			r[st[top--]]=m;
		}
		for(int j=1;j<=m;j++)
		{
			ans+=cnt[h[i][j]][r[j]-j+j-l[j]+1]-cnt[h[i][j]][r[j]-j]-cnt[h[i][j]][j-l[j]];//计算公式（有点复杂）
		}
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 7：题解：AT_abc420_f [ABC420F] kirinuki

- 作者：ahtfd3101（UID 385499）
- 发布时间：2025-08-25 16:40
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/9quoql84

考虑 $k=n\times m$ 的时候怎么做。

对于每个格子预处理出其到上方第一个障碍物的距离 $A_{i,j}$，枚举矩形下边界 $d$，对于一对左右边界 $[l,r]$，上边界的取值有 $\min_{i=l}^r A_{d,i}$ 种。

于是问题转化为：给定长度为 $m$，值域为 $n$ 的数列 $a=A_d$，求出所有区间的 $\min$ 之和。不妨 $\forall x\in[1,n]$，去求出所有 $min\ge x$ 的子区间（以下称为合法区间）的个数 $c_x$，答案即为 $\sum x(c_x-c_{x+1})$。

从小到大扫描最小值 $x$。每次 $x$ 增大时，所有包含 $x$ 的子区间将不再合法。我们可以维护所有极大（左右均不可延伸）的合法区间，初始只有一个 $[1,m]$。对于一个极大合法区间，它的所有子区间都合法。一个极大区间在 $x$ 增大时可能分裂为两个，删掉原来的贡献并加上新的贡献即可。

直接 `set` 维护可以做到单 $\log$。用单调栈处理出每个位置左边第一个**小于**它的位置 $l_i$ 和右边第一个**小于等于**它的位置 $r_i$，找到将要分裂区间的左右端点，可以线性。

回到原问题，原问题限制矩形大小不能超过 $k$。知道了区间长度 $len$ 之后，对于区间高度 $h$ 的限制有 $h\times len\le k$，即 $len\le\lfloor\frac{k}{h}\rfloor$。这对于合法区间多了一重长度限制。

同样地从小到大扫描最小值 $x$，此时我们要求满足 $min\ge\min(\lfloor\frac{k}{len}\rfloor,x)$ 的合法子区间计入答案。最小值一旦确定，合法子区间的长度上界 $lim=\min(\lfloor\frac{k}{x}\rfloor,m)$ 也确定了。这时一个长度为 $len$ 的极大区间（自身不一定合法）包含的所有长度不超过 $lim$ 的子区间合法，合法子区间个数是 $\begin{cases}\frac{1}{2}len(len+1)&(len\le lim)\\\frac{1}{2}(len+len-lim+1)lim&(len>lim) \end{cases}$。

于是我们成功处理了极大区间分裂产生的影响。还有一个问题需要考虑：$lim$ 值的改变。$lim$ 只会从 $m$ 开始单调不增地变化，所有 $len\ge lim$ 的极大区间在变化时受到影响，长度恰好为 $lim$ 的 $len-lim+1$ 个子区间不再合法。开桶 $cnt_i$ 记录 $len=i$ 的区间个数，$sum$ 记录 $len\ge lim$ 的极大区间长度之和，$w$ 记录 $len\ge lim$ 的极大区间数量。一格一格跳，在 $lim\gets lim-1$ 时，总变化量是 $sum-(lim-1)w$。与此同时，用 $cnt$ 数组更新 $sum$ 和 $w$ 的值。以上所有信息在极大区间分裂都可以 $O(1)$ 维护。

每一行的时间复杂度是 $O(m+n)$，总复杂度 $O(nm+n^2)$。如果 $n>m$，不妨交换 $n,m$，最终复杂度 $O(nm)$。

[Code](https://atcoder.jp/contests/abc420/submissions/68802133)。

:::info[题外话]
为什么场上会了调不完？为什么场上会了调不完？为什么场上会了调不完？
:::

---

### 题解 8：题解：AT_abc420_f [ABC420F] kirinuki

- 作者：nbhs23a28（UID 1271868）
- 发布时间：2025-08-27 14:10
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/4mkogce5

神秘题。（虽然赛时通过率极低，但这有紫？弱化版 [P1950](https://www.luogu.com.cn/problem/P1950) 是绿）

对于这种计数题，我们有一种常见的想法，枚举长方形底边，然后在 $O(M)$ 内计算每层贡献，层间转移可以用前缀和维护。考虑如何处理，首先根据经验我们有一种经典处理方法——单调栈维护以每种高度为最小值的左右边界（不要管官方题解什么笛卡尔树了）。

接下来考虑如何计数。我们发现，单调栈维护下，包含该列的长方形并不会重复计数，故我们只需每次处理出包含该列的长方形个数即可。具体而言，确定必选列下，对于每种宽度，在固定高度下其可选数构成 $1,2,3,\cdots,x,x,\cdots,x,x-1,x-2,\cdots,1$ 先增然后不变最终减的等差数列拼接，其中 $x=\min(i-l+1,r-i+1)$，为可选最大数量。

在没有面积限制条件下，每个产生的贡献就是该序列求和再乘上 $h_i$。注意到本题还有面积限制，但这是小问题，把序列劈开，宽度小于 $K/h_i$ 乘上最大限制 $h_i$，否则乘上最大限制 $K/d$，维护是容易的。

时间复杂度 $O(NM)$ 足以通过本题，代码就不贴了。

---

### 题解 9：题解：AT_abc420_f [ABC420F] kirinuki

- 作者：zyn0309（UID 864310）
- 发布时间：2025-08-25 17:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fd7gqipg

[题目传送门](https://www.luogu.com.cn/problem/AT_abc420_f)
## 思路
考虑固定底在哪一行。定义 $cnt_{i,j}$ 代表固定底不变且高度不超过 $i$，宽不超过 $j$，选出大小不超过 $k$ 的矩形的方案数。定义 $cnt'_{i,j}$ 代表高度等于 $i$，宽不超过 $j$，选出大小不超过 $k$ 的矩形的方案数。

可以首先用 $O(nm)$ 递推求出 $cnt'$，对 $cnt'$ 的第一维做前缀和就可以得到 $cnt$ 了。

$cnt'_{i,j}$ 的递推式为：

$cnt'_{i,j}=[i \times j \le k] + 2 \times cnt'_{i,j-1} - cnt'_{i,j-2}$。

组合意义为一个 $i$ 行 $j$ 列的矩阵的答案等于两个 $i$ 行 $j-1$ 列的矩阵的答案减去中间重合的 $i$ 行 $j-2$ 列的矩阵的答案加上自己作为合法矩阵的答案。

定义 $height_{i,j}$ 代表从第 $i$ 行第 $j$ 列，只经过非障碍，最多向上走几格，容易在 $O(nm)$ 的时间内求出。

然后可以分别统计 $height$ 里的每个值对于答案的贡献。具体的，枚举所有行，对每一行的 $height$ 建立出笛卡尔树。由于笛卡尔树上一个结点的权值一定是子树内最小的，说明子树内所有结点都可以选高度不大于当前 $height$ 的，设点 $u$ 子树大小为 $siz_u$。在统计 $u$ 的答案时将答案加上 $cnt_{height_u,siz_u}$ 即可（$height_u$ 指当前枚举的这一行的 $height$）。但是这样显然会算重，因为在 $u$ 的父结点 $fa$ 处有的答案已经被统计过了，所以还要减去 $cnt_{height_{fa},siz_u}$。

使用单调栈建笛卡尔树，时间复杂度 $O(nm)$。

## Code
```cpp
#include<bits/stdc++.h>
namespace fast_IO{
	#define IOSIZE 100000
		char ibuf[IOSIZE], obuf[IOSIZE], *p1 = ibuf, *p2 = ibuf, *p3 = obuf;
	#define getchar() ((p1==p2)and(p2=(p1=ibuf)+fread(ibuf,1,IOSIZE,stdin),p1==p2)?(EOF):(*p1++))
	#define putchar(x) ((p3==obuf+IOSIZE)&&(fwrite(obuf,p3-obuf,1,stdout),p3=obuf),*p3++=x)
	#define isdigit(ch) (ch>47&&ch<58)
	#define isspace(ch) (ch<33)
		template<typename T> inline T read() { T s = 0; int w = 1; char ch; while (ch = getchar(), !isdigit(ch) and (ch != EOF)) if (ch == '-') w = -1; if (ch == EOF) return false; while (isdigit(ch)) s = s * 10 + ch - 48, ch = getchar(); return s * w; }
		template<typename T> inline bool read(T &s) { s = 0; int w = 1; char ch; while (ch = getchar(), !isdigit(ch) and (ch != EOF)) if (ch == '-') w = -1; if (ch == EOF) return false; while (isdigit(ch)) s = s * 10 + ch - 48, ch = getchar(); return s *= w, true; }
		template<typename T> inline void print(T x) { if (x < 0) putchar('-'), x = -x; if (x > 9) print(x / 10); putchar(x % 10 + 48); }
		inline bool read(char &s) { while (s = getchar(), isspace(s)); return true; }
		inline bool read(char *s) { char ch; while (ch = getchar(), isspace(ch)); if (ch == EOF) return false; while (!isspace(ch)) *s++ = ch, ch = getchar(); *s = '\000'; return true; }
		inline void print(char x) { putchar(x); }
		inline void print(char *x) { while (*x) putchar(*x++); }
		inline void print(const char *x) { for (int i = 0; x[i]; i++) putchar(x[i]); }
		inline bool read(std::string& s) { s = ""; char ch; while (ch = getchar(), isspace(ch)); if (ch == EOF) return false; while (!isspace(ch)) s += ch, ch = getchar(); return true; }
		inline void print(std::string x) { for (int i = 0, n = x.size(); i < n; i++) putchar(x[i]); }
		inline bool read(bool &b) { char ch; while(ch=getchar(), isspace(ch)); b=ch^48; return true; }
		inline void print(bool b) { putchar(b+48); }
		template<typename T, typename... T1> inline int read(T& a, T1&... other) { return read(a) + read(other...); }
		template<typename T, typename... T1> inline void print(T a, T1... other) { print(a), print(other...); }
		struct Fast_IO { ~Fast_IO() { fwrite(obuf, p3 - obuf, 1, stdout); } } io;
		template<typename T> Fast_IO& operator >> (Fast_IO &io, T &b) { return read(b), io; }
		template<typename T> Fast_IO& operator << (Fast_IO &io, T b) { return print(b), io; }
	#define cout io
	#define cin io
}using namespace fast_IO;
using namespace std;
#define int long long
const int N=5e5+10;
int n,m,k,s[N],len,lson[N],rson[N],ans,siz[N];
vector<int>h;
vector<vector<int> >cnt;
inline void make_tree(){
	for(int i=0;i<=m;++i)lson[i]=rson[i]=0;
	len=0;
	for(int i=1;i<=m;++i){
	  int last=0;
	  while(len){
		if(h[s[len]]>h[i]){
		  last=s[len];
		  --len;
		}
		else break;
	  }
	  rson[s[len]]=i;
	  lson[i]=last;
	  s[++len]=i;
	}
}
inline void solve(int u,int limit){
	siz[u]=1;
	if(lson[u]){
	  solve(lson[u],h[u]+1);
	  siz[u]+=siz[lson[u]];
	}
	if(rson[u]){
	  solve(rson[u],h[u]+1);
	  siz[u]+=siz[rson[u]];
	}
	ans+=cnt[h[u]][siz[u]]-cnt[limit-1][siz[u]];
}
signed main(){
	cin>>n>>m>>k;
	vector<vector<char> >c(n+1,vector<char>(m+1));
	vector<vector<int> >height(n+1,vector<int>(m+1));
	cnt=height;
	for(int i=1;i<=n;++i)
	for(int j=1;j<=m;++j){
	  cin>>c[i][j];
	  if(c[i][j]=='.')height[i][j]=height[i-1][j]+1;
	}
	for(int i=1;i<=n;++i)
	for(int j=1;j<=m;++j)
	  cnt[i][j]=(i*j<=k)+2*cnt[i][j-1]-((j!=1)?cnt[i][j-2]:0);
	for(int i=1;i<=n;++i)
	for(int j=1;j<=m;++j)
	  cnt[i][j]+=cnt[i-1][j];
	for(int i=1;i<=n;++i){
	  h=height[i];
	  make_tree();
	  solve(rson[0],1);
	}
	cout<<ans<<"\n";
	return 0;
}

```

---

### 题解 10：题解：AT_abc420_f [ABC420F] kirinuki

- 作者：yh2023zlh（UID 1396080）
- 发布时间：2026-04-03 08:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hp8kuhg9

讲一个轮椅做法。

---

有一句金句是这样的：
> 一些问题不知怎么解时，加上一些限制或许会变容易。

我们发现直接算不好算，考虑分治，也就是每次处理包含 $mid$ 的矩形。

这时有两种方案，一种时处理包含 $x=mid$ 的，一种是处理 $y=mid$ 的。我们发现，如果枚举出矩形覆盖了这条直线的哪一区间，就能快速计算贡献。而枚举区间是平方级别的，于是选择当前分治区域较小的一边暴力即可。

时间复杂度 $O(nm\log nm)$，具体的实现可以看代码。
```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const int N=5e5+7;
int n,m;
vector<ll> a[N],nxt[N],pre[N],up[N],dw[N];
ll ans,k;
bool op;
char ch;
ll c(ll n,ll m,ll k){
	n=min(n,k),m=min(m,k);
	if(n+m-1<=k) return n*m;
	return (n+m-k)*(k-m-n+1)/2+n*m;
}
void func(int sx,int sy,int ex,int ey){
	if(sx>ex||sy>ey) return;
	if(ex-sx>ey-sy){
		ll mid=sx+ex>>1;
		func(sx,sy,mid-1,ey),func(mid+1,sy,ex,ey);
		for(int i=sy;i<=ey;i++){
			ll mn=sx-1,mx=ex+1;
			for(int j=i;j<=ey&&(j-i+1)<=k;j++){
				if(a[mid][j]) break;
				mn=max(mn,up[mid][j]),mx=min(mx,dw[mid][j]);
				ans+=c(mid-mn,mx-mid,k/(j-i+1));
			}
		}
	}
	else{
		ll mid=sy+ey>>1;
		func(sx,sy,ex,mid-1),func(sx,mid+1,ex,ey);
		for(int i=sx;i<=ex;i++){
			ll mn=sy-1,mx=ey+1;
			for(int j=i;j<=ex&&(j-i+1)<=k;j++){
				if(a[j][mid]) break;
				mn=max(mn,pre[j][mid]),mx=min(mx,nxt[j][mid]);
				ans+=c(mid-mn,mx-mid,k/(j-i+1));
			}
		}
	}
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m>>k;
	for(int i=1;i<=max(n,m);i++){
		a[i].push_back(0);
		pre[i].push_back(0),nxt[i].push_back(0);
		up[i].push_back(0),dw[i].push_back(0);
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m;j++) cin>>ch,a[i].push_back(ch=='#'?1:0);
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m;j++){
			pre[i].push_back((a[i][j]?j:pre[i].back()));
			nxt[i].push_back(0);
		}
		nxt[i][m]=(a[i][m]?m:m+1);
		for(int j=m-1;j>=1;j--){
			nxt[i][j]=(a[i][j]?j:nxt[i][j+1]);
		}
	}
	for(int j=1;j<=m;j++){
		for(int i=1;i<=n;i++){
			if(a[i][j]) up[i].push_back(i);
			else if(i==1) up[i].push_back(0);
			else up[i].push_back(up[i-1][j]);
		}
		for(int i=n;i>=1;i--){
			if(a[i][j]) dw[i].push_back(i);
			else if(i==n) dw[i].push_back(n+1);
			else dw[i].push_back(dw[i+1][j]);
		}
	}
	func(1,1,n,m);
	cout<<ans;
	return 0;
}
```
值得一说的是，分治到一定程度时，总是 $x$ 轴与 $y$ 轴循环折半，这也解释了为什么 k-D tree 的建立方式是合理的。

---

### 题解 11：AT_abc420_f 题解

- 作者：I_will_AKIOI（UID 565265）
- 发布时间：2026-02-10 17:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jigpw3js

考虑悬线法，即按照行 $i$ 从小到大扫一遍，然后对于每一列 $j$ 记录 $(i,j)$ 上方第一个 `#` 到 $(i,j)$ 的距离。设为 $a_j$。

接着我们考虑如何计算贡献。把 $i$ 当作矩形的底边，考虑把这个矩形的贡献挂在其底边包含的 $a$ 最小的点上，若 $a$ 相同则定义在前面的更小。预处理出 $l_j$ 表示 $j$ 左边第一个满足 $a_k\le a_j$ 的 $k$，$r_j$ 表示 $j$ 右边第一个满足 $a_k<a_j$ 的 $k$。

我们枚举了 $j$ 并得到了 $a_j$，接着考虑枚举矩形的高度 $h\in[1,a_j]$ 进行计算。矩形的底边长度 $\displaystyle\in\Big[1,\frac{k}{h}\Big]$，并且底边要在 $[l_j+1,r_j-1]$ 之间。

设 $f(x,y)$ 表示把长度不超过 $y$ 的边放到长度为 $x$ 的格子里的方案数。答案为 $\displaystyle\sum_{i=1}^{\min(x,y)} (x-i+1)=\frac{1}{2}y(2x-y+1)$。

那么上述问题的答案就是把边任意放到 $r_j-l_j+1$ 的格子内，减去没有碰到 $j$ 的方案。即 $f(r_j-l_j+1,\frac{k}{h})-f(j-l_j-1,\frac{k}{h})-f(r_j-j-1,\frac{k}{h})$。

枚举高度 $h$ 并带入上述式子可以打出一个暴力。考虑优化。

发现 $\frac{k}{h}$ 只有 $\sqrt{nm}$ 种取值，$f$ 中的 $r_j-l_j+1$ 是 $m$ 级别的。考虑一下根号分治，若 $m>n$ 则把原数组旋转一下，交换 $n,m$。这样两个都是 $\sqrt{nm}$ 级别的。

最后整除分块处理出 $\frac{k}{a_j}$ 包含的整块和散块，对于整块可以前缀和，散块直接计入答案。最终时间复杂度为 $O(nm+\min(n,m)\sqrt{nm})=O(nm)$。

```cpp
#include<bits/stdc++.h>
#define int long long
#define N 500005
#define M 2505
using namespace std;
int n,m,k,len,ans,cnt,a[N],s[N],pre[N],suf[N],l[M*2],r[M*2],f[N*10],sum[M][M*2];
char c[N*10],d[N*10];
int fun(int l,int x)
{
	x=min(x,l);
	return (2*l-x+1)*x/2;
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m>>k;
	for(int i=1;i<=n;i++) for(int j=1;j<=m;j++) cin>>c[(i-1)*m+j];
	if(n<m)
	{
		for(int i=1;i<=n*m;i++) d[i]=c[i];
		for(int i=1;i<=n;i++) for(int j=1;j<=m;j++) c[(m-j)*n+i]=d[(i-1)*m+j];
		swap(n,m);
	}
	int st=1;
	while(st<=k)
	{
		int to=k/(k/st);
		cnt++;
		l[cnt]=st;
		r[cnt]=to;
		for(int i=st;i<=to;i++) f[i]=cnt;
		st=to+1;
	}
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=m;j++)
		{
			pre[j]=0,suf[j]=m+1;
			if(c[(i-1)*m+j]=='#') a[j]=0;
			else a[j]++;
		}
		len=0;
		for(int j=1;j<=m;j++)
		{
			while(len&&a[j]<a[s[len]]) suf[s[len--]]=j;
			s[++len]=j;
		}
		len=0;
		for(int j=m;j>=1;j--)
		{
			while(len&&a[j]<=a[s[len]]) pre[s[len--]]=j;
			s[++len]=j;
		}
		for(int j=1;j<=m;j++)
		{
			if(a[j]==0) continue;
			int L=j-pre[j]-1,R=suf[j]-j-1,len=suf[j]-pre[j]-1,x=min(a[j],k);
			sum[len][1]++;
			sum[len][f[x]]--;
			sum[L][1]--;
			sum[L][f[x]]++;
			sum[R][1]--;
			sum[R][f[x]]++;
			int h=l[f[x]],w=k/h;
			ans+=(x-h+1)*(fun(len,w)-fun(L,w)-fun(R,w));
		}
	}
	for(int i=1;i<=m;i++)
	{
		for(int j=1;j<=cnt;j++)
		{
			sum[i][j]+=sum[i][j-1];
			int h=l[j],w=k/h;
			ans+=(r[j]-l[j]+1)*sum[i][j]*fun(i,w);
		}
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 12：ABC420F 题解

- 作者：vector_returning（UID 507348）
- 发布时间：2025-08-27 11:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lolod7aw

好像就我用了这个奇怪的 $O(nm\alpha(n) + m \log m)$ 做法，场上把两处 $n,m$ 写反没调出来。  
### 前置知识  
并查集，树状数组，单调队列。  
### Solution
考虑枚举矩形的最左侧的那一列，统计对应的合法矩形个数，最后相加即可。  

令 $l_{i,j}$ 表示从格子 $(i,j)$ 开始，向右延申最多多少格子，不会碰到障碍，格子 $(i,j)$ 也计入统计。  

那么，假设枚举到的是 $(x,c),(x+1,c),\cdots,(y,c)$，那么，假如不考虑矩形面积小于等于 $k$ 的限制，那么对应的合法矩形个数将是 $\min\limits_{i=x}^y l_{i,c}$。  

也就是说，在**不考虑面积限制**的情况下，一种枚举方案对应的矩形合法方案数**仅取决于其 $l$ 值最小的格子**。  

那么，考虑枚举这个 $l$ 值最小的格子，计算出有多少种合法的枚举左侧第一列的方案，使得这个格子是 $l$ 值最小的，那么假设**不考虑面积限制**，就可以直接得出答案了。  

此处实现有一些简单的技巧：若同一列多个格子的 $l$ 值一致，那么行数更小的格子视作 $l$ 值更小；可以使用单调队列均摊 $O(1)$ 求出每个格子的同一列最近的 $l$ 值更小的格子。

现在考虑面积小于等于 $k$ 的限制。  

假设枚举了 $(x,y)$ 作为 $l$ 值最小的格子，令其 $l$ 值为 $p$，且 $(l-1,y),(r+1,y)$ 分别是 $y$ 列中，与 $(x,y)$ 最近的行数更小且 $l$ 值更小的格子，与 $(x,y)$ 最近的行数更大且 $l$ 值更小的格子。  

那么，原本没有面积限制的情况下，任意选择 $l \le a \le b \le r$，选中 $y$ 列的 $a$ 到 $b$ 行的格子都是一种合理的枚举方案。  

但是若 $\lfloor \frac{b-a+1}{k}\rfloor \lt p$，那么实际上枚举 $(a,y),(a+1,y),\cdots,(b,y)$ 对应的合法矩形方案数仅会受到 $b-a+1$ 的值的约束，而不是当前 $(x,y)$ 的 $l$ 值 $p$ 的约束。  

考虑先只统计 $\lfloor \frac{b-a+1}{k}\rfloor \ge p$，也就是 $b-a+1 \le \lfloor\frac{p}{k}\rfloor$ 的情况。  

::::info[现在需要求解一个这样的问题]
有 $a+b-1$ 个从左到右排列的格子，一个非负整数 $lim$。  

称从左边开始第 $a$ 个格子为中心格子。  

那么现在需要选择不超过 $lim$ 个连续格子使得包含中心格子，问有多少种方案。  
::::    
:::::info[解决方案]
令 $x$ 表示从中心格子开始向左边数，一共有多少个格子被选中了。。  

现在，需要对于 $\forall x \in [1,a]$，计算出对应的合法的右端点的个数。  

可能存在一部分 $x$，其右端点的可选集合必然是 $[a,a+b-1]$，要满足这个，则 $x+b-1 \le lim$，即 $x \le lim-b+1$。  

那么这一部分 $x$ 的总贡献就是 $\max(0,lim-b+1)\cdot b$。  

对于 $x \gt lim-b+1$，其贡献将会是 $\max(0,lim-x+1)$。  

这一部分的最小 $x$ 将会是 $\max(0,lim-b+1)+1$，最大的 $x$ 将会是 $\min(lim,a)$，分别求出贡献值，然后这一部分 $x$ 的贡献的累加形式是一个等差数列，刚才求解了最大值最小值，并且公差为 $1$，直接算总和就行了。

时间复杂度 $O(1)$。  
:::::  

最后，需要统计有多少种选择方案 $(a,y),(a+1,y),\cdots,(b,y)$ 满足 $\lfloor\frac{k}{b-a+1}\rfloor \lt \min\limits_{i=a}^b l_{i,y}$，每种此类方案都会再贡献 $\lfloor\frac{k}{b-a+1}\rfloor$ 的答案。  

考虑从小到大枚举 $b-a+1$ 的值，计算有多少选择同一列连续 $b-a+1$ 行的方案，使得不覆盖任意一个 $l$ 值小于等于 $b-a+1$ 的点。  

随着 $b-a+1$ 的增大，原来能覆盖的点不会变得不能覆盖，所以可以每次暴力更新能覆盖的点。  

然后，对于一列中长度为 $len$ 的极大的连续可覆盖格子，其贡献的选择方案数是 $len-\lfloor\frac{k}{b-a+1}\rfloor+1$。  

那么，考虑定义两个数组 $sum,cnt$，每个 $len$ 都会导致 $sum_{len} \leftarrow sum_{len}+len,cnt_{len}\leftarrow cnt_{len}+1$。  

那么，当前 $b-a+1$ 对应的选择方案数就是：  
$\sum\limits_{i=b-a+1}^n (sum_{i}-cnt_{i}\cdot(b-a)) = \sum\limits_{i=b-a+1}^nsum_i - (\sum\limits_{i=b-a+1}^{n}cnt_i)(b-a)$。    

这个选择方案数乘上  $\lfloor\frac{k}{b-a+1}\rfloor$ 就是这个 $b-a+1$ 对应的答案总贡献了。  

$sum,cnt$ 都可以用树状数组维护，同一列的极大连续可覆盖格子则可以用并查集维护。  

```cpp
#include <bits/stdc++.h>
using namespace std;
#define FOR(i,a,b) for(auto i=(a);i<=(b);i++)
#define REP(i,a,b) for(auto i=(a);i>=(b);i--)
#define FORK(i,a,b,k) for(auto i=(a);i<=(b);i+=(k))
#define REPK(i,a,b,k) for(auto i=(a);i>=(b);i-=(k))
#define pb push_back
#define mkpr make_pair
typedef long long ll;
typedef pair<int,int> pii;
typedef pair<ll,ll> pll;
typedef vector<int> vi;
template<class T>
void ckmx(T& a,T b){
    a=max(a,b);
}
template<class T>
void ckmn(T& a,T b){
    a=min(a,b);
}
template<class T>
T gcd(T a,T b){
    return !b?a:gcd(b,a%b);
}
template<class T>
T lcm(T a,T b){
    return a/gcd(a,b)*b;
}
#define gc getchar()
#define eb emplace_back
#define pc putchar
#define ep empty()
#define fi first
#define se second
#define pln pc('\n');
#define islower(ch) (ch>='a'&&ch<='z')
#define isupper(ch) (ch>='A'&&ch<='Z')
#define isalpha(ch) (islower(ch)||isupper(ch))
template<class T>
void wrint(T x){
    if(x<0){
        x=-x;
        pc('-');
    }
    if(x>=10){
        wrint(x/10);
    }
    pc(x%10^48);
}
template<class T>
void wrintln(T x){
    wrint(x);
    pln
}
template<class T>
void read(T& x){
    x=0;
    int f=1;
    char ch=gc;
    while(!isdigit(ch)){
        if(ch=='-')f=-1;
        ch=gc;
    }
    while(isdigit(ch)){
        x=(x<<1)+(x<<3)+(ch^48);
        ch=gc;
    }
    x*=f;
}
void ioopti(){
    ios::sync_with_stdio(0);
    cin.tie(0);
}
const int maxn=5e6+5;
struct UNIONFIND{
    int fa[maxn],siz[maxn];
    void init(){
        FOR(i,1,maxn-1)fa[i]=i,siz[i]=0;
    }
    int get(int x){
        return x==fa[x]?x:fa[x]=get(fa[x]);
    }
    void ms(int a,int b){
        if(get(a)!=get(b)){
            siz[get(b)]+=siz[get(a)];
            fa[get(a)]=get(b);
        }
    }
}uf;
struct BIT{
    ll sum[500005];
    int cnt[500005];
    int lowbit(int x){
        return x&-x;
    }  
    void add(int pos,int _v){
        for(;pos<=500004;pos+=lowbit(pos)){
            sum[pos]+=_v;
            cnt[pos]++;
        }
    }
    void del(int pos,int _v){
        for(;pos<=500004;pos+=lowbit(pos)){
            sum[pos]-=_v;
            cnt[pos]--;
        }
    }
    ll _qsum(int pos){
        ll res=0;
        for(;pos;pos-=lowbit(pos)){
            res+=sum[pos];
        }
        return res;
    }
    ll qsum(int l,int r){
        return _qsum(r)-_qsum(l-1);
    }
    int _qcnt(int pos){
        int res=0;
        for(;pos;pos-=lowbit(pos)){
            res+=cnt[pos];
        }
        return res;
    }
    int qcnt(int l,int r){
        return _qcnt(r)-_qcnt(l-1);
    }
}tree;
ll gas(ll s,ll t){
    return (s+t)*(t-s+1)/2;
}
ll calc(ll lflen,ll rglen,ll lim){
    // 包括中点的左半部分 =lflen，包括中点的右半部分=rglen
    // lim：长度上限，要求包括中点
    // rglen+lfuse-1 <= lim
    // lfuse <= lim-rglen+1
    ll lfuse=lim-rglen+1;// 左边使用了 lfuse 个或以下时，右边可以填满
    ckmn(lfuse,lflen);
    ll ans=0;
    if(lfuse>0){
        ans+=rglen*lfuse;
    }
    ckmx(lfuse,0ll);

    // 左边使用 lfuse 以上的时候，将会限制长度为 lim
    ll lfmx=min(lflen,lim);// 左边最多选择多长
    // 左边选择 lfuse+1 的话，有 lim-(lfuse+1)
    if(lim-lfmx+1<=lim-(lfuse+1)+1){
        ans+=gas(lim-lfmx+1,lim-(lfuse+1)+1);
    }
    return ans;
}
vector<pii> ids[500005];
void solve(int id_of_test){
    int n,m,k;
    read(n);
    read(m);
    read(k);
    auto id=[&](int i,int j)->int{
        return (i-1)*m+j;
    };
    char s[n+5][m+5];
    FOR(i,1,n){
        scanf("%s",s[i]+1);
    }
    int rg[n+5][m+5];
    FOR(i,1,n){
        rg[i][m+1]=0;
        REP(j,m,1){
            if(s[i][j]=='.'){
                rg[i][j]=rg[i][j+1]+1;
            }else{
                rg[i][j]=0;
            }
        }
    }
    ll ans=0;
    FOR(col,1,m){
        int lef[n+5],rig[n+5];
        stack<int> stk;
        FOR(row,1,n){
            while(!stk.empty()&&rg[row][col]<rg[stk.top()][col]){
                stk.pop();
            }
            if(stk.empty())lef[row]=1;
            else lef[row]=stk.top()+1;
            stk.push(row);
        }
        while(!stk.empty())stk.pop();
        REP(row,n,1){
            while(!stk.empty()&&rg[row][col]<=rg[stk.top()][col]){
                stk.pop();
            }
            if(stk.empty())rig[row]=n;
            else rig[row]=stk.top()-1;
            stk.push(row);
        }
        FOR(row,1,n){
            if(rg[row][col]==0)continue;
            
            int lenlim=k/rg[row][col];// k/lenlim = rg[row][col]，将会是最高限制
            ans+=calc(row-lef[row]+1,rig[row]-row+1,lenlim)*rg[row][col];
         //   printf("(%d,%d): [%d,%d] lenlim %d calc %d\n",row,col,lef[row],rig[row],k/rg[row][col],calc(row-lef[row]+1,rig[row]-row+1,lenlim));
        }
    }
    
    FOR(i,1,n){
        FOR(j,1,m){
            if(rg[i][j])ids[rg[i][j]].eb(mkpr(i,j));
        }
    }
  //  printf("preans %lld\n",ans);
    FOR(len,1,n){
        {
            if(k/len==0)break;
            int up,dw;
            if(len==1)up=m;
            else up=k/(len-1);
            dw=k/len+1;
            ckmn(up,m);
        //    printf("len %d add [%d,%d]\n",len,dw,up);
            // 所有 rg 小于等于 k/len 的格子都不能放，
            // 所有大于当前 m/len 限制的，全部都可以放进去了
            REP(i,up,dw){
                for(auto [x,y]:ids[i]){
                    if(x>=2){
                        if(uf.siz[uf.get(id(x-1,y))]){
                            tree.del(uf.siz[uf.get(id(x-1,y))],uf.siz[uf.get(id(x-1,y))]);
                        }
                    }
                    if(x<n){
                        if(uf.siz[uf.get(id(x+1,y))]){
                            tree.del(uf.siz[uf.get(id(x+1,y))],uf.siz[uf.get(id(x+1,y))]);
                        }
                    }
                    if(x>=2&&uf.siz[uf.get(id(x-1,y))]){
                        if(uf.siz[uf.get(id(x-1,y))]){
                            uf.ms(uf.get(id(x,y)),uf.get(id(x-1,y)));
                        }
                    }
                    if(x<n&&uf.siz[uf.get(id(x+1,y))]){
                        if(uf.siz[uf.get(id(x+1,y))]){
                            uf.ms(uf.get(id(x,y)),uf.get(id(x+1,y)));
                        }
                    }
                    uf.siz[uf.get(id(x,y))]++;
                    tree.add(uf.siz[uf.get(id(x,y))],uf.siz[uf.get(id(x,y))]);
                }
            }
            ans+=(tree.qsum(len,n)-1ll*tree.qcnt(len,n)*(len-1))*(k/len);
        }
    }
    printf("%lld\n",ans);
}
int main()
{
    uf.init();
	int T;
	T=1;
	FOR(_,1,T){
		solve(_);
	}
	return 0;
}
/*
1. 对题意的理解能否和样例对的上？  
2. 每一步操作，能否和自己的想法对应上？  
3. 每一步操作的正确性是否有保证？  
4. 是否考虑到了所有的 case？特别是极限数据。
5. 变量的数据类型是否与其值域匹配？
6. 时间复杂度有保证吗？
7. 空间多少 MB？  
*/
```

---

### 题解 13：题解：AT_abc420_f [ABC420F] kirinuki

- 作者：WaterM（UID 943083）
- 发布时间：2025-08-29 20:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xfd8h3mw

数子矩阵这种东西，大概就是，枚举一个顶点或者枚举一条边。

这里预处理出 $p_{i, j}$ 表示 $(i,j)$ 及以上最近的一个 `#`。这样我们枚举子矩形的下边界，就相当于在这样一个区域里面数面积小于等于 $k$ 的子矩形个数：

![](https://cdn.luogu.com.cn/upload/image_hosting/ebyijm89.png)

套路地，这里使用单调栈处理出 $(i,j)$ 所在的一行中，左边第一个大于它的 $p$ 的位置 $+1$，以及右边第一个大于等于它的 $p$ 的位置 $-1$。分别记作 $l_j$ 和 $r_j$。

这样我们把第 $i$ 行的贡献表示成：  
在左边界为 $l_j$，右边界为 $r_j$，高为 $i-p_{i,j}$ 的矩形区域中，数面积 $\le k$ 且**强制经过第 $j$ 列**（这个条件可以容斥到只和底边长度有关）的子矩形个数，再对 $j$ 累加。

这里对于单独一个 $j$ 的贡献，可以写成 $f(r_j-l_j+1,h) - f(j - l_j, h) - f(r_j - j, h)$，其中 $h=i-p_{i,j}$，以及 $f(w, h)$ 表示宽为 $w$，高为 $h$ 的矩形区域中，面积小于等于 $k$ 的子矩形个数。

然后 $f(w,h)=\sum_{i=1}^w (w-i+1) \times \min(\lfloor k/i \rfloor, h)$，用前缀和 $O(m^2)$ 轻松预处理，询问是 $O(1)$ 的。

总复杂度 $O(nm+m^2)$。当然，如果 $m$ 很大，可以把矩阵转置不影响答案。

总复杂度 $O(nm)$。

[submission.](https://atcoder.jp/contests/abc420/submissions/68880563)

---

