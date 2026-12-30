# AT_jsc2019_qual_c Cell Inversion

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_jsc2019_qual_c

## 题目描述

有 $2N$ 个格子从左到右排成一行，给定一个长度为 $2N$ 的字符串 $S$，表示每个格子的颜色。

从左起第 $i$ 个格子的颜色由 $S$ 的第 $i$ 个字符决定，如果是 `B`，则为黑色，如果是 `W`，则为白色。

你需要进行恰好 $N$ 次操作。每次操作选择两个不同的格子，将这两个格子及它们之间所有格子的颜色全部反转（黑变白，白变黑）。

在所有操作过程中，每个格子只能被选择一次，也就是说，每个格子恰好被选中一次。

请计算，经过 $N$ 次操作后，所有格子都变成白色的方案数。答案对 $10^9+7$ 取模。如果不存在这样的方案，请输出 $0$。

这里，如果存在某个 $i$ $(1 \leq i \leq N)$，第 $i$ 次操作所选的两个格子的组合不同，则认为两种方案不同。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $S$

## 输出格式

输出经过 $N$ 次操作后所有格子都变成白色的方案数，对 $10^9+7$ 取模。如果不存在这样的方案，则输出 $0$。

## 样例

### 样例输入 #1

```text
2
BWWB
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
4
BWBBWWWB
```

### 样例输出 #2

```text
288
```

### 样例输入 #3

```text
5
WWWWWWWWWW
```

### 样例输出 #3

```text
0
```

## 提示

### 限制条件

- $1 \leq N \leq 10^5$
- $|S| = 2N$
- $S$ 的每个字符都是 `B` 或 `W`。

### 样例解释 1

将所有格子变成白色的方案有如下 $4$ 种：

- 第一次操作选择第 $1$ 和第 $3$ 个格子，第二次操作选择第 $2$ 和第 $4$ 个格子。
- 第一次操作选择第 $2$ 和第 $4$ 个格子，第二次操作选择第 $1$ 和第 $3$ 个格子。
- 第一次操作选择第 $1$ 和第 $4$ 个格子，第二次操作选择第 $2$ 和第 $3$ 个格子。
- 第一次操作选择第 $2$ 和第 $3$ 个格子，第二次操作选择第 $1$ 和第 $4$ 个格子。

由 ChatGPT 4.1 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_jsc2019_qual_c Cell Inversion

- 作者：HD0X（UID 545470）
- 发布时间：2024-12-04 18:43
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/cxioza9f

鲜花：太愚蠢，只会 $O(n \log n)$，喜提最劣解。

请叫我模拟赛多测不清空仙人。

题意略。

## 思路
容易发现，所有的情况都是由一种情况变化来的，所以只要找出一种合法情况，就可以推出所有情况。

先说结论，对于每个未选位置，找到最近的下一个未选的相同字符，且中间差偶数（ $\text{0}$ 也行）个位置。如果这样选的方案合法，就一定有解，否则无解。

关于正确性，可以从有解的方案通过交换左或右节点得到。

容易得到，两端区间可以交换，当且仅当它们有相交部分，因为每个位置我们只关心被覆盖次数的奇偶性。

当方案中存在奇区间时，一定另外存在奇数数个相交的奇区间，所以可以变化。

关于判断合法，可以使用差分（虽然模拟赛时只想起用线段树）。

而每次向后找下一个相同字符且下标差为偶数的位置时，可以用类似并查集思想维护，是一个完全跑不满的 $O(n \log n)$，完全可以接受。

统计答案时，对每个区间开始位置，乘上这个点被覆盖次数，最后乘上全排列 $A_{n}^{n}$ 即是答案，因为覆盖顺序并不重要。证明留作读者思考~~其实是打表发现的，会的大佬请教教我。~~

## CODE
树状数组版

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int MAXN=2e5+10,mod=1e9+7;
int a[MAXN],c[MAXN],n,T,nxt[MAXN][2][2],pre[MAXN];
string s;
bool vis[MAXN],st[MAXN];
int lowbit(int x) 
{
	return x&-x;
}
int sum(int num)
{
	int ret=0;
	for(int i=num;i;i-=lowbit(i))
	{
		ret+=c[i];
	}
	return ret;
}
void add(int x,int k)
{
	for(int i=x;i<=n*2+1;i+=lowbit(i)) c[i]+=k;
}
int find(int x,int u)
{
	if(vis[x])
	{
		return nxt[x][u][1]=find(nxt[x][u][1],u);
	}
	else return x;
}
signed main()
{
	T=1;
	pre[0]=1;
	for(int i=1;i<=MAXN-10;i++) pre[i]=pre[i-1]*i%mod;
	while(T--)
	{
		cin>>n;
		for(int i=1;i<=2*n+1;i++) c[i]=0;
		cin>>s;
		for(int i=1;i<=2*n;i++) a[i]=(s[i-1]=='B'),vis[i]=0;
		nxt[2*n][1][0]=nxt[2*n][1][1]=nxt[2*n][0][0]=nxt[2*n][0][1]=2*n+1;
		for(int i=2*n-1;i>=1;i--) 
		{
			if(a[i+1]==a[i]) nxt[i][a[i]][0]=i+1,nxt[i][a[i]^1][0]=nxt[i+1][a[i]^1][1];
			else nxt[i][a[i]][0]=nxt[i+1][a[i]][1],nxt[i][a[i]^1][0]=i+1;
			nxt[i][a[i]][1]=nxt[i+1][a[i]][0];
			nxt[i][a[i]^1][1]=nxt[i+1][a[i]^1][0];
		}
		bool f=0;
		for(int i=1;i<2*n;i++)
		{
			nxt[i][a[i]][0]=find(nxt[i][a[i]][0],a[i]);
			if(vis[i]==1) 
			{
				continue;	
			}
			else if(nxt[i][a[i]][0]<=2*n) 
			{
				st[i]=1;
				vis[nxt[i][a[i]][0]]=1;
				add(i,1);
				add(nxt[i][a[i]][0]+1,-1);
				nxt[i][a[i]][0]=nxt[nxt[i][a[i]][0]][a[i]][1];
			}
			else 
			{
				f=1;
				break;
			}
		}
		if(f)
		{
			for(int i=1;i<=2*n;i++) vis[i]=st[i]=0; 
			cout<<0<<endl;
			continue;
		}
		for(int i=1;i<=2*n;i++)
		{
			if(sum(i)%2!=a[i])
			{
				f=1;
				break;
			}
		}
		if(f)
		{
			for(int i=1;i<=2*n;i++) vis[i]=st[i]=0; 
			cout<<0<<endl;
			continue;
		}
		int ans=pre[n];
		for(int i=1;i<=2*n;i++)
		{
			if(st[i])
			{
				ans=ans*sum(i)%mod;
			}
			st[i]=vis[i]=0;
		}
		cout<<ans<<endl;
	}
	return 0;
}
```
差分版~~其实没什么差别~~

```cpp
#include <bits/stdc++.h>
using namespace std;
const int MAXN=2e5+10,mod=1e9+7;
int a[MAXN],b[MAXN],n,T,nxt[MAXN][2][2],fac[MAXN];
string s;
bool vis[MAXN],st[MAXN];
int find(int x,int u)
{
	if(vis[x])
	{
		return nxt[x][u][1]=find(nxt[x][u][1],u);
	}
	else return x;
}
signed main()
{
	T=1;
	fac[1]=1;
	for(int i=2;i<=MAXN-10;i++) fac[i]=1ll*fac[i-1]*i%mod;
	while(T--)
	{
		cin>>n;
		for(int i=1;i<=2*n+1;i++) b[i]=0;
		cin>>s;
		for(int i=1;i<=2*n;i++) a[i]=(s[i-1]=='B'),vis[i]=0;
		nxt[2*n][1][0]=nxt[2*n][1][1]=nxt[2*n][0][0]=nxt[2*n][0][1]=2*n+1;
		for(int i=2*n-1;i>=1;i--) 
		{
			if(a[i+1]==a[i]) nxt[i][a[i]][0]=i+1,nxt[i][a[i]^1][0]=nxt[i+1][a[i]^1][1];
			else nxt[i][a[i]][0]=nxt[i+1][a[i]][1],nxt[i][a[i]^1][0]=i+1;
			nxt[i][a[i]][1]=nxt[i+1][a[i]][0];
			nxt[i][a[i]^1][1]=nxt[i+1][a[i]^1][0];
		}
		bool f=0;
		for(int i=1;i<2*n;i++)
		{
			nxt[i][a[i]][0]=find(nxt[i][a[i]][0],a[i]);
			if(vis[i]==1) 
			{
				continue;	
			}
			else if(nxt[i][a[i]][0]<=2*n) 
			{
				st[i]=1;
				vis[nxt[i][a[i]][0]]=1;
				b[i]++;
				--b[nxt[i][a[i]][0]+1];
				nxt[i][a[i]][0]=nxt[nxt[i][a[i]][0]][a[i]][1];
			}
			else 
			{
				f=1;
				break;
			}
		}
		if(f)
		{
			for(int i=1;i<=2*n;i++) vis[i]=st[i]=0; 
			cout<<0<<endl;
			continue;
		}
		for(int i=1;i<=2*n;i++)
		{
			b[i]=b[i-1]+b[i];
			if(b[i]%2!=a[i])
			{
				f=1;
				break;
			}
		}
		if(f)
		{
			for(int i=1;i<=2*n;i++) vis[i]=st[i]=0; 
			cout<<0<<endl;
			continue;
		}
		int ans=fac[n];
		for(int i=1;i<=2*n;i++)
		{
			if(st[i])
			{
				ans=1ll*ans*b[i]%mod;
			}
			st[i]=vis[i]=0;
		}
		cout<<ans<<endl;
	}
	return 0;
}
```

---

### 题解 2：题解：AT_jsc2019_qual_c Cell Inversion

- 作者：zyn0309（UID 864310）
- 发布时间：2026-03-20 11:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/52iqyq5r

[$\text{Link}$](https://www.luogu.com.cn/problem/AT_jsc2019_qual_c)

绿题做了 1h，我真厉害。

非常简单的做法。
## 思路
看到题想了 40min 没思路遂先写了个 $O(n^2)$ 的 DP 上去。

我们钦定操作顺序为按照左端点从左到右，最后答案乘上 $n!$ 即可。

定义 $f_{i,j}$ 为处理完了 $1$ 到 $i$，当前有 $j$ 个左端点没有匹配上右端点的方案数，转移代码如下：

```cpp
for(int i=1;i<=n;++i){
  for(int j=0;j<i;++j{ 
    if(s[i]=='B'){
	  if(j&1)f[i][j-1]=add(f[i][j-1],f[i-1][j]*j%mod);
	  else f[i][j+1]=add(f[i][j+1],f[i-1][j]);
	}
    else{
      if(!(j&1))j&&(f[i][j-1]=add(f[i][j-1],f[i-1[j]*j%mod));
	  else f[i][j+1]=add(f[i][j+1],f[i-1][j]);
	}
  }
}
```

解释一下这个式子，根据前面过来的区间数量的奇偶性，就能唯一确定当前位置是要当左端点还是右端点。复杂度 $O(n^2)$。

然后卡了很久都没有思路，输出了一下 DP 数组，发现对于每个 $i$，只有一个 $j$ 有值。

再观察一下上面的式子，发现每个值都只会朝一个位置转移，而初值只有一个位置有值，所以对于每个 $i$ 也只有一个位置有值。那我们在 DP 的时候只访问有值即可。

时间复杂度 $O(n)$。

## Code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e3+10,mod=1e9+7;
int n;
string s;
inline int add(int a,int b){return ((a+=b)>=mod)?(a-mod):a;}
inline int norm(int a,int b){return ((a-=b)<0)?(a+mod):a;}
map<int,int>f[2];
signed main(){
	cin>>n>>s;
	n<<=1,s=' '+s;
	int opt=0;
	f[0][0]=1;
	for(int i=1;i<=n;++i){
	  opt^=1;
	  f[opt].clear();
	  for(auto p:f[!opt]){
		int j=p.first;
	    if(s[i]=='B'){
		  if(j&1)f[opt][j-1]=add(f[opt][j-1],f[!opt][j]*j%mod);
		  else f[opt][j+1]=add(f[opt][j+1],f[!opt][j]);
		}
	    else{
	      if(!(j&1))j&&(f[opt][j-1]=add(f[opt][j-1],f[!opt][j]*j%mod));
		  else f[opt][j+1]=add(f[opt][j+1],f[!opt][j]);
		}
	  }
	}
	n>>=1;
	for(int i=2;i<=n;++i)f[opt][0]=f[opt][0]*i%mod;
	cout<<f[opt][0]<<"\n";
	return 0;
}
```

---

### 题解 3：AT_jsc2019_qual_c Cell Inversion 题解

- 作者：qzhwlzy（UID 294382）
- 发布时间：2023-03-21 21:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/a4x95zje

## 题目大意

有 $2\times n$ 个格子排成一排，每个格子非黑即白。定义一次操作为选择 $1\le l<r\le n$，将 $[l,r]$ 之间的格子全部反色（黑变白，白变黑）。求每个格子恰好均被选择一次作为端点且最终格子全为白色的操作方案数。

## 思路

显然每个格子均恰好被选择一次作为端点意味着一共只有 $n$ 次操作。若一个格子最初是黑色，那么它必须被进行奇数次反色，否则需要偶数次。

首先不难发现，操作之间的顺序不会影响最终格子的颜色。因为对于固定的操作 $[l_1,r_1],[l_2,r_2],\ldots,[l_n,r_n]$，每个格子被包含于对应操作区间的个数是一定的，即 $\forall i$，满足 $i\in [l_x,r_x]$ 的 $x$ 的个数是一定的，所以每个格子被反色的次数也是一定的，这也就意味着最终结果是一定的。

其次，若确定了每个格子作为左端点或右端点，最终的结果也是一定的。因为操作 $[l_i,r_i],[l_j,r_j]$ 和 $[l_i,r_j],[l_j,r_i]$ 的效果是一样的（假设 $l_i<l_j<r_i<r_j$，画图可得，两种方案的效果均为将 $[l_i,l_j)\cap(r_i,r_j]$ 反色）。所以现在的问题就是确定每个格子是作为左端点还是右端点。

对于格子 $i$，假设其左边有 $l$ 个格子作为左端点，$r$ 个格子被作为右端点（$l+r = i-1$）。那么，若格子 $i$ 为左端点，就有 $(l-r+1)$ 个操作区间“穿过”了格子 $i$，否则有 $(l-r)$ 个。注意到它们的奇偶性不同，所以两种只有一种可取，也就是说，此时 $i$ 作为左端点还是右端点被唯一确定了。又因为第 $1$ 个格子一定是左端点，所以我们用这种类似归纳法的方法确定了每个格子会作为左端点还是右端点。

对于左起第 $i$ 个作为右端点的格子，假设其左边作为左端点的格子数量为 $p_i$。那么，对于左起第 $1$ 个作为右端点的格子，其有 $p_1$ 种左端点的选法；第 $2$ 个作为右端点的格子就有 $(p_2 - 1)$ 种，如此下去。所以一共有 $\prod\limits_{i=1}^n(p_i - i + 1)$ 种左右端点配对的方法。又因为这 $n$ 个操作有 $n!$ 种排列顺序，所以一共的方案数就是 $n!\times\prod\limits_{i=1}^n(p_i - i + 1)$。

```cpp
#include<iostream>
#include<cstdio>
#define maxn 100005
#define ll long long
#define mod 1000000007
using namespace std;
int n,a[maxn*2],numl,numr,totl; char x; ll ans=1LL;
// numl 表示左起还有多少个左端点未被配对，即上文中的穿过 i 的区间数量 (l-r)
// numr 表示左起有几个格子作为右端点
// totl 表示一共有几个格子作为左端点
int main(){
      scanf("%d\n",&n); for(int i=1;i<=n*2;i++){scanf("%1c",&x); a[i]=(x=='B'); if(i<=n) ans=ans*i%mod;}
      numl=totl=1; for(int i=2;i<n*2;i++){
            if(a[i]!=numl%2){numl++; totl++;} // a[i] 应为左端点
            else{numl--; numr++; ans=(ans*(totl-numr+1)%mod)%mod;} // a[i] 应为右端点
      } numr++; ans=(ans*(totl-numr+1)%mod)%mod;
      if(totl!=n||!a[1]||!a[2*n]) printf("0"); else printf("%lld",ans);
      // 若 a[1] 或 a[2*n] 是白色或左右端点数量不等则不可能全为白
      return 0;
}
```

---

### 题解 4：题解：AT_jsc2019_qual_c Cell Inversion

- 作者：include13_fAKe（UID 490484）
- 发布时间：2026-03-20 15:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9espe4mg

首先，**任何为 `W` 的位置都需要偶数个区间覆盖，任何为 `B` 的位置都需要奇数个区间覆盖**。

然后我们可以发现，如果我们想在一个位置增加一个区间（以保证区间数目的「奇偶性」），就只需要把它设为「左括号」即可。如果不增加，则设为「右括号」，注意接下来的下一个位置的区间会**减少一个**。

然后计算左括号和右括号**自由配对**的方案数即可，但要保证每一对都是左括号在右括号左边。

时间复杂度 $O(n)$。

```cpp
#include<bits/stdc++.h>
#define int long long
#define mp(a,b) make_pair(a,b)
using namespace std;

inline int read(){
	int a=0,b=1;
	char c=getchar();
	while(!isdigit(c)){
		if(c=='-')	b=-1;
		c=getchar();
	}
	while(isdigit(c)){
		a=(a<<1)+(a<<3)+(c-'0');
		c=getchar();
	}
	return a*b;
} 
inline void write(int x){
	if(x<0)	putchar('-'),x=-x;
	if(x>=10)	write(x/10);
	putchar(x%10+48);
}
inline void write1(int x){
	write(x),putchar(' ');
}
inline void write2(int x){
	write(x),putchar('\n');
}
const int mod=1e9+7;
int n;
int a[5*114514];
int include13=1;
#undef int
int main(){
	#define int long long
	n=read();
	for(int i=1;i<=n;i++)	include13*=i,include13%=mod; 
	int tmp=0;
	n*=2;
	for(int i=1;i<=n;i++){
		char c=getchar();
		if(c=='B'){
			if(tmp%2==0){
				tmp++;
				a[i]=1;
			}
			else{
				tmp--;
				a[i]=-1;
			}
		}
		else{
			if(tmp%2==0){
				tmp--;
				a[i]=-1;
			}
			else{
				tmp++;
				a[i]=1;
			}
		}
		if(tmp<0)	include13=0;
//		cout<<'#'<<i<<' '<<tmp<<' '<<a[i]<<endl;
	}
	int _=0;
	for(int i=n;i>=1;i--){
		if(a[i]==-1)	_++;
		else	include13*=_,include13%=mod,_--; 
	}
	write2(include13);
	return 0;
}//重振绵中荣光我辈义不容辞，重振四川荣光我辈义不容辞！ 
```

---

