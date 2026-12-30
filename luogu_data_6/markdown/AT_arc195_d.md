# AT_arc195_d [ARC195D] Swap and Erase

- 难度：省选/NOI−（difficulty=6）
- 标签：动态规划 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc195_d

## 题目描述

给定一个数列 $ A = (A_1, \ldots, A_N) $。你可以对 $ A $ 进行以下两种操作，顺序和次数不限：

1. **交换操作**：设操作前 $ A $ 的长度为 $ K $。选择满足 $ 1 \leq i \leq K - 1 $ 的整数 $ i $，交换 $ A $ 的第 $ i $ 项和第 $ (i+1) $ 项。
2. **删除操作**：设操作前 $ A $ 的长度为 $ K $。选择满足 $ 1 \leq i \leq K $ 且 $ A $ 的前 $ i $ 项全部相等的整数 $ i $，删除 $ A $ 的前 $ i $ 项。

请求出将 $ A $ 变为空数列所需的最小总操作次数。

给定 $ T $ 个测试用例，请分别求解。

## 输入格式

输入通过标准输入给出，格式如下：

> $ T $  
> $\mathrm{case}_1$  
> $\mathrm{case}_2$  
> $\vdots$  
> $\mathrm{case}_T$

每个测试用例的格式为：

> $ N $ $ A_1 $ $ A_2 $ $ \ldots $ $ A_N $

## 输出格式

对每个测试用例，输出一行答案。

## 样例

### 样例输入 #1

```text
3
5
1 1 2 1 2
4
4 2 1 3
11
1 2 1 2 1 2 1 2 1 2 1
```

### 样例输出 #1

```text
3
4
8
```

## 提示

### 约束条件
- $ 1 \leq T \leq 10^5 $
- $ 2 \leq N \leq 2 \times 10^5 $
- $ 1 \leq A_i \leq N $
- 所有测试用例的 $ N $ 之和不超过 $ 2 \times 10^5 $
- 输入值均为整数

### 样例解释 1

对于第一个测试用例，可通过以下 3 次操作清空数列：
1. 交换第 3 项和第 4 项，得到 $ (1, 1, 1, 2, 2) $。
2. 删除前 3 项（均为 1），得到 $ (2, 2) $。
3. 删除前 2 项（均为 2），数列清空。

对于第二个测试用例，只能通过 4 次删除操作（每次删除第 1 项）清空数列，且无法在 3 次或更少操作内完成。

翻译由 DeepSeek R1 完成

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：题解：AT_arc195_d [ARC195D] Swap and Erase

- 作者：Magnus2012（UID 1697429）
- 发布时间：2025-11-19 21:23
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/3jqh9jjr

## 题意

分两种操作：交换相邻元素或者消掉 $A$ 数组的最长相同前缀。每种操作都会产生 $1$ 的代价。

现在问你花最小代价使 $A$ 消完。

## 解题思路

首先我们观察到可以先交换再消，考虑怎么交换可以使答案更优。

因为肯定不会出现反复横跳的情况，所以假设所有点都往左交换，于是考虑交换 $i,i-1$ 会产生什么贡献，分类讨论一下。如果 $a_{i-2} = a_{i}$，则可以让 $i,i-2$ 一起被消，可以产生 $1$ 的贡献，如果 $a_{i+1} = a_{i-1}$，那也会产生 $1$ 的贡献，但是交换就会产生 $1$ 的代价。我们看看如果交换 $i,i-2$，则等价于将 $i-1,i-2$ 这个整体与 $i$ 交换，产生的贡献最多跟交换一个产生的最多贡献是一样的。

所以，形式化地总结来说，一个点的移动至多只会另两个点产生贡献，且每个点只能产生 $1$ 的贡献（即一个点不能因为重复交换而重复产生贡献），多次的交换操作可以等价于讲一个点与一个区间交换，这样产生的贡献至多为 $2$，所以每个点至多交换一次肯定是最优的。

这样就大大消减了状态数，于是我们记 $f_{i,0/1}$ 表示 $i$ 这位数是否与 $i-1$ 交换的最小代价，不交换的代价可以由 $i-1$ 交换或不交换的状态转移来，而交换的代价只能由 $i-2$ 交换和不交换的状态转移来（如果 $i-1$ 和 $i$ 都交换的话，等价于 $i-2$ 向右交换了 $2$ 位，由推出的性质可知这是不优的）。

转移细节看看代码吧，注意点边界情况：

## Code

```
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned long long
#define uint unsigned int
#define i128 __int128
#define ld long double
#define fir first
#define sec second
#define pii pair<int,int>
#define pll pair<ll,ll>
#define ls(x) (x<<1)
#define rs(x) (x<<1|1)
#define lowbit(x) (x&-x)
using namespace std;
namespace FastIO{ //这是禁忌秘术
	const int Size=1<<21;
	char ibuf[Size],obuf[Size],*p1=ibuf,*p2=ibuf,*p3=obuf;
	#define getchar() (p1==p2&&(p2=(p1=ibuf)+fread(ibuf,1,Size,stdin),p1==p2)?EOF:*p1++)
	#define putchar(x) (p3-obuf<Size?(*p3++=(x)):(fwrite(obuf,1,p3-obuf,stdout),p3=obuf,*p3++=(x)))
	inline void flush(){if(p3>obuf) fwrite(obuf,1,p3-obuf,stdout),p3=obuf;}
	template<class T>
	T read(T&x){
		x=0;bool f=false;char ch=getchar();
		while(!isdigit(ch)) f|=!(ch^'-'),ch=getchar();
		while(isdigit(ch)) x=(x<<1)+(x<<3)+(ch&0xF),ch=getchar();
		x=(f?-x:x);return x;
	}template<class T>
	int reads(T*s){
		char ch=getchar();int len=0;
		while(ch==' '||ch=='\n'||ch=='\r') ch=getchar();
		while(ch!=' '&&ch!='\n'&&ch!=EOF&&ch!='\r') s[len++]=ch,ch=getchar();
		s[len]='\0';return len;
	}template<class T>
	T readd(T&x){
		x=0;bool f=false;char ch=getchar();
		while(!isdigit(ch)) f|=!(ch^'-'),ch=getchar();
		while(isdigit(ch)) x=x*10+(ch&0xF),ch=getchar();
		if(ch=='.'){ch=getchar();T d=1;while(isdigit(ch)) d*=0.1,x+=d*(ch&0xF),ch=getchar();}
		x=(f?-x:x);return x;
	}template<class T>
	void write(T x,char ch=' '){
		if(x<0) putchar('-'),x=-x;
		char tmp[41];int cnt=0;
		while(x>9) tmp[cnt++]=x%10+'0',x/=10;tmp[cnt++]=x+'0';
		while(cnt) putchar(tmp[--cnt]);putchar(ch);
	}template<class T>
	void writes(T x,int l=0,int r=-1){
		if(~r){for(int i=l;i<=r;i++) putchar(x[i]);}
		else{for(int i=l;x[i];i++) putchar(x[i]);}
	}template<class T>
	void writed(T x,int p=6,char ch=' '){
		if(x<0) putchar('-'),x=-x;
		T d=0.5;for(int i=0;i<p;i++) d*=0.1;x+=d;
		i128 g=(i128)(x);p?write(g,'.'):write(g,ch);
		if(p){T f=x-g;for(int i=0,d;i<p;i++) f*=10,d=(int)(f),putchar(d+'0'),f-=d;putchar(ch);}
	}
}
using namespace FastIO;
const int N=2e5+10,INF=0x3f3f3f3f;
int dp[N][2],n,m,T;
ll a[N];
void solve(int l,int r){
	dp[l-1][0]=0,dp[l-1][1]=INF;
	for(int i=l;i<=r;i++){
		dp[i][0]=dp[i-1][0]+(a[i]!=a[i-1]||i==l);
		dp[i][1]=INF;
		if(i>l) dp[i][0]=min(dp[i][0],dp[i-1][1]+(a[i]!=a[i-2]||i==l+1));
		if(i>l+1){
			dp[i][1]=dp[i-2][0]+(a[i]!=a[i-1])+(a[i]!=a[i-2])+1;
			if(i>3) dp[i][1]=min(dp[i][1],dp[i-2][1]+(a[i]!=a[i-1])+(a[i]!=a[i-3])+1);
		}
	}
}
void work(){
	read(n);
	for(int i=1;i<=n;i++) read(a[i]);
	solve(1,n);
	write(min(dp[n][0],dp[n][1]),'\n');
}
int main(){
//	freopen("swap.in","r",stdin);
//	freopen("swap.out","w",stdout);
	read(T);
	while(T--) work();
	flush();
	return 0;
}
```

---

### 题解 2：题解：AT_arc195_d [ARC195D] Swap and Erase

- 作者：_32_qwq（UID 556362）
- 发布时间：2025-04-14 22:04
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/0mar6p56

UPD：2025.4.17 修改了一处笔误。

显然我们是进行完了操作一再进行操作二，显然操作二的答案等于连续段的数目，即 $a_i\ne a_{i-1}$ 的数目加一。

**Lemma**：每个数最多只被交换一次。

**Proof**：考虑反证：

注意到反复横跳显然不优，如果跳过去之后被换的另一个数被继续交换，显然一定存在一个数一直往一个方向走，即 `a b c`，变成了 `b c a`，因此只存在一个数往一边走的情况。

对于一直往一边走的情况，不妨假设一直向右走，走的区间为 $[l,r](r-l\ge 2)$，考察变化量。

注意到 $[l+1,r]$ 中的数的相对位置不会改变，所以减少的不等号最多就有：$(l-1,l),(l,l+1),(r,r+1)$ 这么三对，然后新增的判定是 $(l-1,l+1),(r,l),(l,r+1)$。因为我们操作两次，所以我们不等号得减少 $3$ 个，因此第一组全是不等号，第二组全是等号，容易发现 $a_{r+1}\ne a_r=a_l=a_{r+1}$，显然矛盾。

因此一个数被右移两格显然不优，如果右移更多格的话，相对位置显然仍然不变，因此可以用相同的推导发现最多减少两个不等号，因此每个数最多只交换一次。

结论证完了，代码就很好写了，定义 $f_{i,0/1}$ 表示 $i$ 是否和 $i-1$ 交换，讨论一下转移即可。

```cpp
#include<bits/stdc++.h>
#define endl '\n'
using namespace std;
const int N=2e5+5;
int T,n,a[N],f[N][2];
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>T;
	while(T--){
		cin>>n;
		for(int i=1;i<=n;++i) cin>>a[i];
		f[0][0]=0;
		for(int i=1;i<=n;++i){
			f[i][0]=f[i-1][0]+(a[i]!=a[i-1]);
			if(i>1) f[i][0]=min(f[i][0],f[i-1][1]+(a[i]!=a[i-2]));
			if(i>2){
				f[i][1]=f[i-2][0]+(a[i]!=a[i-1])+(a[i]!=a[i-2])+1;
				if(i>3) f[i][1]=min(f[i][1],f[i-2][1]+(a[i]!=a[i-1])+(a[i]!=a[i-3])+1);
			} else f[i][1]=0x3f3f3f3f;
		}
		cout<<f[n][0]<<endl;
	}
	return 0;
}
```

---

### 题解 3：题解：AT_arc195_d [ARC195D] Swap and Erase

- 作者：emmoy（UID 874990）
- 发布时间：2025-03-26 14:40
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/zv9jbn15

~~感性~~证明一下每个数最多只会被换一次的结论。

我们考虑怎样交换才是优的，举个栗子：

```
A B A B
```

显然交换中间的 `A` 和 `B` 才是优的。

所以说我们得到一个结论：只有在交换后，$2$ 操作的数量减两次及以上才会更优，但一次操作最多减两次，所以交换后，$2$ 操作的数量减两次才会更优。

我们考虑对于同一个数，交换两次会发生什么。

那么就是说，你一共要减少四次 $2$ 操作，才能使交换两次比交换两次以下更优。

但是我们又发现，你对于同一个数交换两次，最多只会影响三个数，也就是说最多只会减少三个 $2$ 操作，所以显然是不优的。

那么交换两次已经是不优的了，那么交换两次以上也是不优的了。

所以每个数最多只会被交换一次。

如果有了这个结论，剩下的就很简单了。

设 $f_{i,0/1}$ 表示对于序列 $a_1,a_2,\dots,a_i$，将 $a_i$ 与 $a_{i-1}$ 不换/换时，最少要几次操作才能将序列清空。

然后就可以列出 dp 方程：

$$
\begin{cases}
f_{i,0}=\min(f_{i-1,0}+[a_i\not =a_{i-1}],f_{i-1,1}+[a_i\not=a_{i-2}])\\
f_{i,1}=1+[a_i\not=a_{i-1}]+\min(f_{i-2,0}+[a_i\not=a_{i-2}],f_{i-2,1}+[a_i\not=a_{i-3}])
\end{cases}
$$

~~所以楼上 dp 方程似乎错了？~~

### code

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+10;
const int mod=998244353;
int n,m,a[N],ans;
int f[N][2];
void solve(){
	cin>>n;
	for(int i=1;i<=n;i++) cin>>a[i];
	f[1][0]=1,f[1][1]=mod;
	for(int i=2;i<=n;i++){
		f[i][0]=min(f[i-1][0]+(a[i]!=a[i-1]),f[i-1][1]+(a[i]!=a[i-2]));
		f[i][1]=1+(a[i]!=a[i-1])+f[i-2][0]+(a[i]!=a[i-2]);
		if(i>2) f[i][1]=min(f[i][1],1+(a[i]!=a[i-1])+f[i-2][1]+(a[i]!=a[i-3]));
	}
	cout<<min(f[n][0],f[n][1])<<"\n";
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	int _;
	cin>>_;
	while(_--) solve();
	return 0;
}
```

---

### 题解 4：ARC195D Swap and Erase 题解

- 作者：Sparkle_ZH（UID 265517）
- 发布时间：2025-03-28 08:51
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/zuw5rtig

提供一种贪心做法。

很明显，我们肯定先执行若干次交换操作，再执行若干次删除操作，而删除操作的次数即为交换后**颜色段的个数**。

考虑一次交换操作，把 `a b c d` 变为 `a c b d`。不妨假定 `a` 与 `b` 不同，`b` 与 `c` 不同，`c` 与 `d` 不同，否则交换一定是不优的。

- 类型一：如果 `a` 与 `c` 相同，且 `b` 与 `d` 相同，那么颜色段的个数减少 $2$。
- 类型二：如果 `a` 与 `c` 相同，和 `b` 与 `d` 相同当中，恰有一者成立，那么颜色段的个数减少 $1$。
- 类型三：如果 `a` 与 `c` 不同，且 `b` 与 `d` 不同，那么颜色段的个数不变。

我们的目标是让交换次数 + 颜色段的个数尽可能地小。直观上来说，我们不会执行类型三操作，因为这样只会让答案变大。

让答案变小的唯一方法就是执行类型一操作。这意味着我们只会执行类型一操作吗？

其实不然，考虑下面的例子：

```
2 1 2 3 1 3
```

我们通过对左侧四个数的类型二操作，将序列变为 `2 2 1 3 1 3`，凭空产生了一个类型一操作，从而使答案减小。

因此，我们的策略就是用若干次的类型二操作，产生一些类型一操作，那么答案即为初始时的颜色段个数减去成功执行的类型一操作个数。

下面给出一个更一般的例子：

```
1 2 1 3 2 4 3 5 4 6 5 6
```

操作过程如下：

```
(1 1 2 3) 2 4 3 5 4 6 5 6
1 1 (2 2 3 4) 3 5 4 6 5 6
1 1 2 2 (3 3 4 5) 4 6 5 6
1 1 2 2 3 3 (4 4 5 6) 5 6
1 1 2 2 3 3 4 4 (5 5 6 6)
```

最左侧的 `1 2 1 3` 是类型二操作的起点，每次操作后能产生一个新的类型二操作，逐步向右推进，直到到达最右侧的终点，就能得到一个类型一操作。

观察上述例子的特征，两侧分别有一个 `a b a` 的结构，而中间的数都是 `a b c a` 的结构。我们只需在原序列中找到具有此特征的区间，对一个这样的区间执行上述操作就能使答案减少 $1$。

不过等等，两个不同的区间是否可能有交呢？考虑下面的例子：

```
2 1 2 3 1 3 4 1 4 
```

`2 1 2 3 1 3` 与 `3 1 3 4 1 4` 都是符合条件的的区间，但是中间的 `3 1 3` 只能用一次。

因此，需要注意：答案并不是初始时的颜色段个数，直接减去符合条件的区间个数，而是减去符合条件的区间中，**最多能选出几个互不相交的区间**。

事实上，不难看出这些区间两两不包含，因此从左到右贪心取即可。参考代码如下：

```cpp
for (int i = 1; i <= n; i ++)
	ans += (a[i] != a[i - 1]);
	
a[n + 1] = a[n + 2] = a[n + 3] = 0;
	
for (int i = 1; i <= n; i ++) {
	if (a[i] == a[i + 2] && a[i] != a[i + 1]) { 
		int cur = i + 1; while (1) {
			if (a[cur] == a[cur + 2]) break;
			if (a[cur] != a[cur + 3]) break;
			if (a[cur + 1] == a[cur + 2]) break; 
			cur += 2;
		} 
		if (a[cur] == a[cur + 2]) ans --, i = cur + 1;
	}
}
```

---

### 题解 5：题解：AT_arc195_d [ARC195D] Swap and Erase

- 作者：lalaouye（UID 431289）
- 发布时间：2025-03-25 20:09
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ugp4qf0q

感觉没 B 题难啊，赛时被 B 和 C 合力弄死了，赛后很快过了 D，为什么总是打不好比赛啊......

首先这道题看起来第一个操作使用次数比较有限，因为交换只能交换两个，换多了直接删他不香吗？仔细证明一下发现我们一个数顶多换 $1$ 次，手玩一下就能证了。

然后发现这样就可以 dp 了。设 $f_{i,0/1}$ 表示删完前缀且删之前末尾是 $a_i/a_{i-1}$ 的最小代价，直接转移即可。

代码：


```cpp
int32_t main () {
  // freopen ("1.in", "r", stdin);
  // freopen ("1.out", "w", stdout);
  for (int T (rd ()); T; -- T) {
    n = rd ();
    rep (i, 1, n) a[i] = rd ();
    a[n + 1] = 0;
    int cnt (0);
    f[0][0] = f[0][1] = 0;
    f[1][0] = 1;
    f[1][1] = n + 1;
    rep (i, 2, n) {
      f[i][1] = 2 + min (f[i - 2][0] + (a[i - 2] != a[i]), i > 2 ? (f[i - 2][1] + (a[i - 3] != a[i])) : n + 1);
      f[i][0] = min (f[i - 1][0] + (a[i] != a[i - 1]), f[i - 1][1] + (a[i] != a[i - 2]));
    }
    printf ("%d\n", min (f[n][0], f[n][1]));
  }
}
```

---

### 题解 6：题解：AT_arc195_d [ARC195D] Swap and Erase

- 作者：Rainsleep（UID 666796）
- 发布时间：2025-11-19 20:13
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/78n4qt53

我们可以把操作过程分成两个阶段，毕竟先进行全部的交换操作，再进行所有的删除操作，对比一边换一遍删是不会更劣的。

接下来还需要注意到一个结论，一个数至多被交换一次。我们考虑一次交换带来的影响，设相邻的两个数 $x,y$ 交换后最多可以减少两次操作，即 $x, y, x, y$ 我们交换中间两个数的情况，那么我们有 $1$ 的正收益。考虑交换两次是什么样子，我们把 $x, y, z$ 变成了 $y, z, x$，最好情况下的排列是 $y, x, y, z, x$，我们操作了两次但也只减少了两次操作，所以也是不优的，大于两次的也很容易这么贪心的证出来。

基于这个事实，考虑有 $dp_{i,0/1}$ 表示清空前 $i$ 位，且第 $a_i, a_{i-1}$ 位不进行/进行交换的最小操作次数。转移讨论：

设命题 $P = a_i \ne a_{i - 1}, Q = a_i \neq a_{i - 2}, R = a_i \ne a_{i - 3}$。
+ 当不交换时，讨论前一位的交换情况。
$$dp_{i, 0} = \min(dp_{i - 1, 0} + P, dp_{i - 1, 1} + Q)$$
+ 当交换时，基于上面的分析第 $i - 1$ 位不能再做交换，那么考虑讨论 $i - 2$ 的交换。
$$dp_{i, 1} = 1 + P + \min(dp_{i - 2, 0} + Q, dp_{i - 2, 1} + R)$$

直接转移即可做到 $O(n)$。[代码](https://atcoder.jp/contests/arc195/submissions/71061969)。

## Ex

维护一个序列，每次可以区间加、区间赋值，询问把任意一个区间变成空数列的最小操作次数。$n, m \le 10^5$。

考虑上面的 dp 实质上在做 $\min +$ 卷积，考虑 ddp，我们把转移放到矩阵上。
$$
\begin{bmatrix}
  P&  Q&  +\infty& +\infty\\
  +\infty&  +\infty&  P+Q+1& P+R+1\\
  0&  +\infty&  +\infty& +\infty\\
  +\infty&  0&  +\infty& +\infty
\end{bmatrix}
\begin{bmatrix}
 dp_{i-1,0}\\
 dp_{i-1,1}\\
 dp_{i-2,0}\\
 dp_{i-2,1}
\end{bmatrix}
=
\begin{bmatrix}
 dp_{i,0}\\
 dp_{i,1}\\
 dp_{i-1,0}\\
 dp_{i-1,1}
\end{bmatrix}
$$

那考虑操作分别的意义：
+ 区间加

注意到区间内部的数并不会因为区间加而改变大小关系，只有 $[l, l + 2], [r + 1, r + 3]$ 的会变动，只需要暴力维护这些位置即可，注意到上述的命题 $P, Q, R$ 都会随着 $a$ 改变，所以还需要维护一棵支持区间加、区间推平、单点查的线段树。

+ 区间推平

边界依然按照刚才的方法暴力，注意到推平后 $P = Q = R = 0$，那么中间的矩阵形状是固定的，只需要预处理这样的矩阵的 $k$ 次方直接 pushdown 即可。

+ 询问

先算出 $dp_{1,0/1}, dp_{2,0/1}$ 的值，然后乘上区间的矩阵即可。[代码](http://47.92.197.167:5283/submission/294135)。
```cpp
// ubsan: undefined
// accoders
// 如果命运对你缄默, 那就活给他看。
#pragma GCC optimize(1)
#pragma GCC optimize(2)
#pragma GCC optimize(3)
#pragma GCC optimize("Ofast", "inline", "-ffast-math")
#pragma GCC target("avx,sse2,sse3,sse4,mmx")
#include <bits/stdc++.h>
using namespace std;
typedef long long LL; 
// #define int LL
const int maxn = 1e5 + 10;
const int INF = 0x3f3f3f3f;
int n, m, a[maxn]; 
inline int cmi(int& x, int y) {
  if(y < x) x = y; return x;
}
struct mat {
  int g[4][4];
  inline void E () { 
    for(int i = 0; i < 4; ++ i)
      for(int j = 0; j < 4; ++ j) g[i][j] = INF * (i != j); 
  }  
  mat () { memset(g, 0x3f, sizeof g); }
  inline mat operator * (const mat& b) const {
    mat c;
    for(int i = 0; i < 4; ++ i)
      for(int k = 0; k < 4; ++ k)
        if(g[i][k] != INF) 
          for(int j = 0; j < 4; ++ j) c.g[i][j] = min(c.g[i][j], g[i][k] + b.g[k][j]);
    return c; 
  }
  inline bool operator == (const mat& b) const {
    for(int i = 0; i < 4; ++ i)
      for(int j = 0; j < 4; ++ j) if(g[i][j] != b.g[i][j]) return 0;
    return 1;
  }
  inline void print() {
    for(int i = 0; i < 4; ++ i, cout << '\n')
      for(int j = 0; j < 4; ++ j) {
        if(g[i][j] == INF) cout << -1 << ' ';
        else cout << g[i][j] << ' '; 
      }
  }
} ID; 
inline bool operator != (const mat& a, const mat& b) { return !(a ==  b); }
inline mat make(int P, int Q, int R) {
  mat a;
  a.g[0][0] = P, a.g[0][1] = Q;
  a.g[1][2] = P + Q + 1, a.g[1][3] = P + R + 1;
  a.g[2][0] = a.g[3][1] = 0; 
  return a;
}
mat pw[maxn]; 
inline void init() {
  pw[0].E(), ID.E(); 
  mat e = make(0, 0, 0); 
  for(int i = 1; i <= n; ++ i) pw[i] = pw[i - 1] * e; 
}
namespace sgt1 {
  int as[maxn << 2], ad[maxn << 2];
  inline void ev(int u, int ass, int add) {
    if(ass) as[u] = ass, ad[u] = 0; 
    ad[u] += add;
  }
  inline void dw(int u) {
    ev(u << 1, as[u], ad[u]);
    ev(u << 1 | 1, as[u], ad[u]); 
    as[u] = 0, ad[u] = 0; 
  }
  inline void modf(int u, int l, int r, int ql, int qr, int ass, int add) {
    if(ql <= l && r <= qr) return ev(u, ass, add);
    int mid = l + r >> 1; dw(u); 
    if(ql <= mid) modf(u << 1, l, mid, ql, qr, ass, add);
    if(qr > mid) modf(u << 1 | 1, mid + 1, r, ql, qr, ass, add); 
  }
  inline int Q(int u, int l, int r, int p) {
    if(l == r) return as[u] + ad[u];
    int mid = l + r >> 1; dw(u); 
    if(p <= mid) return Q(u << 1, l, mid, p);
    else return Q(u << 1 | 1, mid + 1, r, p);
  }
}
inline mat fpow(mat a, int b) {
  mat c; c.E();
  for(; b; b >>= 1, a = a * a)  
    if(b & 1) c = c * a;
  return c;
}
namespace sgt2 {
  mat g[maxn << 2];
  mat as[maxn << 2];
  inline void pu(int u) {
    g[u] = g[u << 1 | 1] * g[u << 1 ]; 
  }
  inline void dw(int u, int l, int r) {
    int mid = l + r >> 1;
    if(as[u] != ID) {
      as[u << 1] = g[u << 1] = pw[mid - l + 1];
      as[u << 1 | 1] = g[u << 1 | 1] = pw[r - mid]; 
      as[u].E(); 
    }
  }
  inline void modf1(int u, int l, int r, int p, mat k) {
    if(l == r) return g[u] = k, void();
    int mid = l + r >> 1; dw(u, l, r);
    if(p <= mid) modf1(u << 1, l, mid, p, k);
    else modf1(u << 1 | 1, mid + 1, r, p, k); 
    pu(u); 
  }
  inline void modf2(int u, int l, int r, int ql, int qr) {
    // if(as[u] != ID) return ;
    if(ql <= l && r <= qr) return as[u] = g[u] = pw[r - l + 1], void();
    dw(u, l, r); 
    int mid = l + r >> 1;
    if(ql <= mid) modf2(u << 1, l, mid, ql, qr);
    if(qr > mid) modf2(u << 1 | 1, mid + 1, r, ql, qr);
    pu(u); 
  }
  inline mat Q(int u, int l, int r, int ql, int qr) {
    if(ql <= l && r <= qr) return g[u];
    int mid = l + r >> 1; dw(u, l, r); 
    if(qr <= mid) return Q(u << 1, l, mid, ql, qr);
    if(ql > mid) return Q(u << 1 | 1, mid + 1, r, ql, qr);
    return Q(u << 1 | 1, mid + 1, r, ql, qr) * Q(u << 1, l, mid, ql, qr);
  }
  inline void build(int u, int l, int r) {
    as[u].E(), g[u].E();
    if(l == r) return ;
    int mid = l + r >> 1;
    build(u << 1, l, mid), build(u << 1 | 1, mid + 1, r), pu(u); 
  }
}
inline void maintain(int l, int r) {
  for(int i = l - 3; i <= min(n, l + 2); ++ i) {
    if(i >= 1) a[i] = sgt1::Q(1, 1, n ,i);
    if((i - 3 >= 0) && i >= l) {
      int P = a[i] != a[i - 1];
      int Q = a[i] != a[i - 2];
      int R = a[i] != a[i - 3]; 
      sgt2::modf1(1, 1, n, i, make(P, Q, R)); 
    }
  }
  for(int i = r - 2; i <= min(r + 3, n); ++ i) {
    if(i >= 1) a[i] = sgt1::Q(1, 1, n, i); 
    if((i - 3 >= 0) && (i > r)) {
      int P = a[i] != a[i - 1];
      int Q = a[i] != a[i - 2];
      int R = a[i] != a[i - 3]; 
      sgt2::modf1(1, 1, n, i, make(P, Q, R)); 
    }
  }
}
inline void solve0(int l, int r, int x) {
  sgt1::modf(1, 1, n, l, r, 0, x);
  maintain(l, r); 
}
inline void solve1(int l, int r, int x) {
  sgt1::modf(1, 1, n, l, r, x, 0);
  maintain(l, r); 
  if(l + 3 <= r) sgt2::modf2(1, 1, n, l + 3, r); 
}
inline int Q(int l, int r) {
  if(l == r) return 1;
  auto debug = ID;
  a[l] = sgt1::Q(1, 1, n, l), a[l + 1] = sgt1::Q(1, 1, n, l + 1);
  mat ans;
  // al, al+1
  ans.g[0][0] = 1 + (a[l] != a[l + 1]);
  ans.g[1][0] = ans.g[0][0] + 1;
  ans.g[2][0] = 1;
  ans.g[3][0] = INF;
  if(l + 2 <= r) {
    auto G = sgt2::Q(1, 1, n, l + 2, r);
    ans = G * ans;
  }
  return min(ans.g[0][0], ans.g[1][0]); 
}
signed main() {
  freopen("swap.in", "r", stdin);
  freopen("swap.out", "w", stdout);
  ios :: sync_with_stdio(false);
  cin.tie(0), cout.tie(0);
  cin >> n >> m;
  init();
  sgt2::build(1, 1, n); 
  for(int i = 1; i <= n; ++ i) {
    cin >> a[i];
    sgt1::modf(1, 1, n, i, i, a[i], 0);
    if(i >= 3) sgt2::modf1(1, 1, n, i, make(a[i] != a[i - 1], a[i] != a[i - 2], a[i] != a[i - 3])); 
  }
  for(int i = 1; i <= m; ++ i) {
    int op, l, r, x;
    cin >> op >> l >> r;
    if(op == 1) {
      cin >> x;
      solve0(l, r, x); 
    } else if (op == 2) {
      cin >> x, solve1(l, r, x);  
    } else {
      cout << Q(l, r) << '\n'; 
    }
  }
  return 0;
}

```

---

### 题解 7：[ARC195D] Swap and Erase

- 作者：Genius_Star（UID 979266）
- 发布时间：2026-10-26 09:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/53hp7pzh

怎么被这题击败了，一直贪……

### 思路：

显然问题可以转化为交换若干次后的连续段数加上交换次数的最小值。

考虑什么样的交换是更优的，容易发现只有 $a, b, a, b$ 的情况，交换中间两个变成 $a, a, b, b$，即将原来四个连续段变成两个了；再考虑什么操作是不劣的，即对于 $a, b, a, c$，交换中间 $b, a$ 变成 $a, a, b, c$ 是不劣的。

进一步的，考虑深层的性质，任何一个数最多只会涉及一次交换，分析一下，第一次交换要么变成 $a, a, b, b$，此时不可能再交换它了（因为和旁边的一样），要么变成 $a, a, b, c$，前面 $a$ 不可能再换，后面的 $b$ 和 $c$ 即使出现了 $a, a, b, c, b, c$ 形，也不会涉及到 $b$，所以一定只会交换一次。

那么可以直接 dp 了，定义 $dp_{i, 0/1}$ 表示考虑了 $[1, i]$ 且当且 $i$ 是否和 $i - 1$ 交换了的最小贡献，于是：

$$dp_{i, 0} = \min(dp_{i - 1, 0} + [a_{i - 1} \ne a_i], dp_{i - 1, 1} + [a_{i - 2} \ne a_i]$$

$$dp_{i, 1} = 1 + [a_i \ne a_{i - 1}] + \min(dp_{i - 2, 0} + [a_{i - 2} \ne a_i], dp_{i - 2,. 1} + [a_{i - 3} \ne a_i])$$

直接转移即可，时间复杂度为 $O(n)$。

### 完整代码：

```cpp
#include<bits/stdc++.h>
#define ls(k) k << 1
#define rs(k) k << 1 | 1
#define fi first
#define se second
#define popcnt(x) __builtin_popcountll(x)
#define open(s1, s2) freopen(s1, "r", stdin), freopen(s2, "w", stdout);
using namespace std;
typedef __int128 __;
typedef long double lb;
typedef double db;
typedef unsigned long long ull;
typedef long long ll;
const int N = 2e5 + 10, inf = 1e9;
inline ll read(){
    ll x = 0, f = 1;
    char c = getchar();
    while(c < '0' || c > '9'){
        if(c == '-')
          f = -1;
        c = getchar();
    }
    while(c >= '0' && c <= '9'){
        x = (x << 1) + (x << 3) + (c ^ 48);
        c = getchar();
    }
    return x * f;
}
inline void write(ll x){
	if(x < 0){
		putchar('-');
		x = -x;
	}
	if(x > 9)
	  write(x / 10);
	putchar(x % 10 + '0');
}
int T, n;
int a[N], dp[N][2];
inline void solve(){
    n = read();
    for(int i = 1; i <= n; ++i)
      a[i] = read(), dp[i][0] = dp[i][1] = inf;
    dp[1][0] = 1;
    for(int i = 2; i <= n; ++i){
        dp[i][0] = min(dp[i - 1][0] + (a[i - 1] != a[i]), dp[i - 1][1] + (a[i - 2] != a[i]));
        if(i >= 2)
          dp[i][1] = 1 + (a[i] != a[i - 1]) + min(dp[i - 2][0] + (a[i] != a[i - 2]), dp[i - 2][1] + (a[i] != a[i - 3]));
    }
    write(min(dp[n][0], dp[n][1]));
    putchar('\n');
}
int main(){
    T = read();
    while(T--)
      solve();
	return 0;
}
```

---

### 题解 8：题解：AT_arc195_d [ARC195D] Swap and Erase

- 作者：Neil_Qian（UID 367359）
- 发布时间：2026-10-26 08:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tyxp3x2d

发现答案的主要来源是 $x,y,x,y$，交换一次可以减少两个连续段，但是直接贪显然比较错。

有一个性质是 $x,y,y$ 这样的东西 $x$ 肯定不会往后交换。

可以改写一下规则：确定好了最靠前的连续段就删了，那么就可以考虑一个 dp 了：令 $f_{i,j}$ 表示考虑了前 $i$ 个数，现在的最靠前的连续段的值为 $j$ 的最小代价，那么接下来要么 $a_i$ 合并，要么把 $a_i,a_{i+1}$ 交换，这是一个类似 [P11233 [CSP-S 2024] 染色](https://www.luogu.com.cn/problem/P11233) 的全局加、单点修状物的 dp，时间复杂度 $O(n)$。

---

### 题解 9：题解：AT_arc195_d [ARC195D] Swap and Erase

- 作者：george0929（UID 377969）
- 发布时间：2025-11-22 15:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4n353dgg

被蓝题击败了，怎么回事呢？

各种 DP 直接做都行不通，考虑分析性质。

答案是交换次数加上相同值连续段个数。

分析性质没有思路时，不妨先考虑特殊情况。

如果只允许交换一个数，段数最多减少 $2$，欲使答案减少，这个数被交换次数最多不超过 $1$。

假设最优解形态存在一个数被交换多次，先把这个数调回原位，之后只调整这个数必定能得到最优解，而只有一个数能交换的情况就是上述分析的情况。

存在多个数被交换多次可以按上述方法调整证明。

因此直接 DP 即可。$dp_{i,0/1}$ 表示 $[1,i]$，$i$ 是否和前面数交换的答案。

---

### 题解 10：题解：AT_arc195_d [ARC195D] Swap and Erase

- 作者：ax_by_c（UID 622711）
- 发布时间：2025-10-04 19:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ckjdsw7p

不做交换时答案即为段数。

考虑对相邻位置做交换操作后段数的改变，如 $a,b,c,d,e$ 变为 $a,c,d,b,e$，相当于将 $b$ 移除再插入，显然段数至多减少 $1$。

显然这样是不优的，故不会对相邻位置做交换操作，于是设 $f_{i,0/1}$ 表示前 $i$ 个字符，第 $i$ 个是否交换过，的最小答案，转移简单。

时间复杂度 $O(n)$。

:::success[点击查看参考代码]
```cpp
#include<bits/stdc++.h>
#define rep(i,l,r) for(int i=(l),qwp=(r);i<=qwp;i++)
#define per(i,r,l) for(int i=(r),qwp=(l);i>=qwp;i--)
#define repll(i,l,r) for(ll i=(l),qwp=(r);i<=qwp;i++)
#define perll(i,r,l) for(ll i=(r),qwp=(l);i>=qwp;i--)
#define pb push_back
#define ins insert
#define clr clear
#define ers(S,X) (S).erase((S).find((X)))
#define uset unordered_set
#define umap unordered_map
#define mset multiset
#define pct __builtin_popcountll
using namespace std;
namespace ax_by_c{
typedef unsigned long long ull;
typedef long long ll;
typedef double db;
constexpr int intinf=1e9;
constexpr int N=2e5+5;
int n,a[N],f[N][2];
void slv(int _csid,int _csi){
	scanf("%d",&n);rep(i,1,n)scanf("%d",&a[i]);
	rep(i,1,n)rep(j,0,1)f[i][j]=intinf;
	f[1][0]=1,f[2][0]=1+(a[1]!=a[2]),f[2][1]=1+(a[2]!=a[1])+1;
	rep(i,3,n){
		f[i][0]=min(f[i-1][0]+(a[i-1]!=a[i]),f[i-1][1]+(a[i-2]!=a[i]));
		f[i][1]=min(f[i-2][0]+(a[i-2]!=a[i])+(a[i]!=a[i-1]),f[i-2][1]+(a[i-3]!=a[i])+(a[i]!=a[i-1]))+1;
	}
	printf("%d\n",min(f[n][0],f[n][1]));
}
void main(){
	// ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	int T=1,csid=-1;
	// scanf("%d",&csid);
	scanf("%d",&T);
	// scanf("%d",&csid);
	rep(i,1,T)slv(csid,i);
}
}
int main(){string __name="";if(__name!="")freopen((__name+".in").c_str(),"r",stdin),freopen((__name+".out").c_str(),"w",stdout);ax_by_c::main();return 0;}
/*
g++ -std=c++14 -O2 -Wall -Wextra "-Wl,--stack=200000000" A.cpp -o A.exe
A.exe
*/
```
:::

---

