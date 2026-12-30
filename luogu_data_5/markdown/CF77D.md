# CF77D Domino Carpet

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF77D

## 题目描述

……电视麦克又来和你打招呼啦！

厌倦了千篇一律的家具？厌烦了灰色的日常？梦想着在你谦逊的住所里来个头晕目眩的大变样？我们有东西向你推荐！

只需 99.99 美元，这块多米诺地毯就能改变你的人生！你可以把它铺在地板上，挂在墙上，甚至贴在天花板上！除此之外……

看完了广告，病毒 Hexadecimal 也想要一块多米诺地毯，还一心想着在地毯前拍张照。当然了，病毒是绝不会同意花钱买正版地毯的！于是她订了一卡车多米诺骨牌，准备自己动手做这样一块地毯。

原版的多米诺地毯是一块 $n \times m$ 的方格。每个格子都是一个多米诺的一半，并且每个格子可以独立地纵向或横向旋转。纵向放置的多米诺格子如下图：

![](https://cdn.luogu.com.cn/upload/vjudge_pic/CF77D/24b223911e7d414b4105f5f7b384a2c2404033bc.png)

横向放置的多米诺格子如下图：

![](https://cdn.luogu.com.cn/upload/vjudge_pic/CF77D/2e953cc07e102d1dc6925e21d1623a202ee1f98f.png)

注意，有些格子经过旋转后形态不变，但有些则有所不同。

Hexadecimal 买到的多米诺骨牌都是不能切割的 $1 \times 2$ 小块，可以横着也可以竖着放。如果竖着放，那么两半都要是竖向的；如果横着放，两半都必须是横向的。

下面是多米诺竖放和横放时，合法与非法的示例：

![](https://cdn.luogu.com.cn/upload/vjudge_pic/CF77D/5374017256a96c5a451a244dd383a369135da2b6.png)

病毒 Hexadecimal 制作自己的多米诺地毯时，要求满足下列条件：

- 地毯的每个格子都被一个多米诺骨牌覆盖，即没有空格；
- 所有多米诺骨牌都完全放在地毯上，且互不重叠；
- 如果有一个横放的多米诺，其左半部分在第 $j$ 列，则第 $j-1$ 列和第 $j+1$ 列都不能再有左半部分在该列的横放多米诺。

在开始拼装多米诺地毯之前，病毒想知道有多少种满足上述条件的拼装方式，答案需对 $10^9 + 7$ 取模。

你可以假定骨牌的类型和数量都是无限的。

## 输入格式

第一行包含两个整数 $n$ 和 $m$，用空格隔开，表示多米诺地毯的尺寸（$1 \leq n, m \leq 250$）。接下来的 $4n + 1$ 行，每行包含 $4m + 1$ 个字符。

地毯上的每个格子（即一个多米诺的半格）由一个 $3 \times 3$ 的区域描述。这一区域中字符 ‘O’ 表示对应位置有点，‘.’ 表示没有点。

相邻格子之间用字符 ‘#’ 分隔，如示例所示。

保证每个 $3 \times 3$ 区域都合法地描述了某种多米诺的一半。

在所有预测试数据中，多米诺地毯的尺寸为 $2 \times 2$ 和 $4 \times 4$。

## 输出格式

输出一个整数，表示用标准 $1 \times 2$ 多米诺骨牌覆盖整块地毯、同时满足所有条件的不同拼法数量，结果对 $10^9+7$ 取模。

## 样例

### 样例输入 #1

```text
3 4
#################
#O..#...#O.O#...#
#.O.#.O.#.O.#...#
#..O#...#O.O#...#
#################
#O.O#OOO#O.O#...#
#.O.#...#...#.O.#
#O.O#OOO#O.O#...#
#################
#O.O#...#O.O#...#
#...#...#...#.O.#
#O.O#...#O.O#...#
#################
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
2 2
#########
#O.O#O.O#
#.O.#...#
#O.O#O.O#
#########
#...#O.O#
#...#...#
#...#O.O#
#########
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
2 2
#########
#..O#O..#
#...#...#
#O..#..O#
#########
#O..#..O#
#...#...#
#..O#O..#
#########
```

### 样例输出 #3

```text
0
```

## 提示

对第一个样例的说明：所有合法的多米诺地毯拼法如下图所示：

![](https://cdn.luogu.com.cn/upload/vjudge_pic/CF77D/981dbdf83cacdc8575134f74d310175de347a9dc.png)

而下图的拼法是不合法的：

![](https://cdn.luogu.com.cn/upload/vjudge_pic/CF77D/e27d2b360b8d6e5a93ae8ba6b82c2ca4f625b27b.png)

由 ChatGPT 5 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：CF77D Domino Carpet

- 作者：wangziyang_NORE（UID 1186564）
- 发布时间：2025-08-07 14:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xqx9qzhb

### 思路：

输入不说了，屎山。

发现一个非常豪赤的性质：当一个横着的多米诺骨牌占领了两列后，其他的横着的多米诺骨牌不可以侵犯这个多米诺骨牌的领地。所以整个地毯每两列都非常工整。故想到可以设 $dp[i]$ 表示前 $i$ 列全部放满的情况数。考虑转移。

如果第 $i$ 列的多米诺方格非常善，都可以竖着放，那么可以直接从 $dp[i-1]$ 转移，此外还要从 $dp[i-2]*这两行放多米诺骨牌的情况数$，而统计这两行放多米诺骨牌的情况数还需要一个 DP。

传参 $j$ 表示考虑的是 $j$ 和 $j+1$ 列，$dp[i]$ 表示考虑到第 $i$ 行的情况数。那么如果位于第 $i$ 行第 $j$ 列和第 $j+1$ 列的多米诺方格都不是竖着的，那么就可以从 $dp[i-1]$ 转移过来；如果第 $i,i-1$ 行第 $j,j+1$ 列的四个多米诺方格都不是横着的，那么就可以从 $dp[i-2]$ 转移过来。

### 代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const ll mod=1e9+7;
ll n,m,a[255][255],dp[255],f[255];
char ch[1005][1005];
void solve()
{
	for(ll i=2;i<=n<<2;i+=4)
	{
		for(ll j=2;j<=m<<2;j+=4)
		{
			ll cnt=0;
			for(ll x=i;x<=i+2;x++)
				for(ll y=j;y<=j+2;y++)
					cnt+=(ch[x][y]=='O');
			if((cnt==2||cnt==3)&&ch[i][j]=='O'||cnt==6&&ch[i][j+1]=='O') a[(ll)ceil(i/4.0)][(ll)ceil(j/4.0)]=1;
			else if((cnt==2||cnt==3)&&ch[i][j]!='O'||cnt==6&&ch[i][j+1]!='O') a[(ll)ceil(i/4.0)][(ll)ceil(j/4.0)]=2;
			else a[(ll)ceil(i/4.0)][(ll)ceil(j/4.0)]=3;
		}
	}
	return;
}
ll check1(ll j)
{
	if(n&1) return 0;
	for(ll i=1;i<=n;i++) if(a[i][j]==1) return 0;
	return 1;
}
ll check2(ll j)
{
	f[0]=1;
	for(ll i=1;i<=n;i++) f[i]=0;
	for(ll i=1;i<=n;i++)
	{
		if(a[i][j]!=2&&a[i][j+1]!=2) (f[i]+=f[i-1])%=mod;
		if(i>=2&&a[i][j]!=1&&a[i][j+1]!=1&&a[i-1][j]!=1&&a[i-1][j+1]!=1) (f[i]+=f[i-2])%=mod;
	}
	return (f[n]-check1(j)*check1(j+1)+mod)%mod;
}
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	cin>>n>>m;
	for(ll i=1;i<=(n<<2)+1;i++)
		for(ll j=1;j<=(m<<2)+1;j++)
			cin>>ch[i][j];
	solve();
	dp[0]=1;
	for(ll i=1;i<=m;i++)
	{
		if(i==1) dp[i]=dp[i-1]*check1(i)%mod;
		else dp[i]=(dp[i-1]*check1(i)+dp[i-2]*check2(i-1))%mod;
	}
	cout<<dp[m];
	return 0;
}
```

---

### 题解 2：题解：CF77D Domino Carpet

- 作者：SFlyAer（UID 489890）
- 发布时间：2024-09-18 15:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5frzdh3e

没有什么题解，交一发！

首先，最后一个性质非常的重要，这个告诉我们说，如果有一个占领 $j,j+1$ 列的横向骨牌，那么我们可以把这两列割开，不会影响答案。

因此设 $dp_{i}$ 为刚好放完前 $i$ 列的答案。那么如果我们 $i$ 这一列全部放竖着的，就贡献 $dp_{i-1}$，否则贡献 $dp_{i-2}$。

贡献 $dp_{i-2}$ 前面有一个系数，就是 $i-1,i$ 这两列刚好放完且不全部用竖着的的方案数。这个用另外一个 dp 求出即可。

时间复杂度 $\mathcal{O}(nm)$。

```c++
#include <bits/stdc++.h>

using namespace std;

using ll = long long;

const int N = 255;
const ll mod = 1e9+7;

int n,m,a[N][N];
string s[N*4];
ll dp[N];

// 1: hor 2: ver 3: all
int cal(int x,int y){
	int c=0;
	for (int i=x; i<x+4; i++)
		for (int j=y; j<y+4; j++) c+=s[i][j]=='O';
	if (c==0||c==1||c==4||c==5) return 3;
	if (c==2||c==3) return (s[x][y]=='O'?1:2);
	if (c==6) return (s[x+1][y]=='O'?2:1);
}

ll ver(int j){
	int f=(n%2==0);
	for (int i=1; i<=n; i++)
		f&=(a[i][j]!=1);
	return f;
}

ll f[N];
ll hor(int j){
	// j and j+1
	f[0]=1;
	for (int i=1; i<=n; i++) f[i]=0;
	for (int i=1; i<=n; i++){
		if (a[i][j]!=2&&a[i][j+1]!=2){
			f[i]=(f[i]+f[i-1])%mod;
		}
		if (i>=2 && a[i][j]!=1&&a[i][j+1]!=1&&a[i-1][j]!=1&&a[i-1][j+1]!=1){
			f[i]=(f[i]+f[i-2])%mod;
		}
	}
	return (f[n]-ver(j)*ver(j+1)+mod)%mod;
}

int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);

	cin>>n>>m;
	for (int i=1; i<=4*n+1; i++){
		cin>>s[i]; 
		s[i]=" "+s[i];
	}
	for (int i=2; i<=4*n+1; i+=4){
		for (int j=2; j<=4*m+1; j+=4){
			a[(i+2)/4][(j+2)/4]=cal(i,j);
		}
	}
	dp[0]=1;
	for (int i=1; i<=m; i++){
		dp[i]=(dp[i-1]*ver(i)%mod+(i>=2?(dp[i-2]*hor(i-1)%mod):0))%mod;
	}
	cout<<dp[m]<<"\n"; 
	return 0;
}
```

---

### 题解 3：CF77D 题解

- 作者：HBr114514（UID 84773）
- 发布时间：2021-10-29 16:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2igrd2qw

## Update
$2021.11.1$：精简了一些地方的描述，减少 $Latex$ 的使用

## Solution

分析一下每个骨牌上点的形状，$0,1,4,5$ 这四种点是横竖均可的，而 $2,3,6$ 需要区分横竖。

这个输入方式看着就让人烦，先把这一堆字符都给弄成数字的形式，处理出每个位置只能按横竖中某一种方法摆放骨牌还是两种都可以。用两个二进制表示这个位置 是 $1/$ 否 $0$ 可以放横/竖（第 $1/2$ 位二进制）放骨牌。显然两个二进制的值只能取 $1/2/3$，因为骨牌至少可以按照横竖中的某一种方式摆放。

设 $dp[i]$ 表示前 $i$ 列有多少种方案。初值 $dp[0]=1$

对于每一列先看一下所有位置是否能够全放上竖的骨牌，如果所有位置全都可以放竖着的骨牌，则 $dp[i]$ 的初值给为 $dp[i-1]$，否则为 $0$。

若此时不在第一列，则用一个 $cnt[j]$ 表示对于第 $i$ 列和第 $i-1$ 列中，前 $j$ 行的总方案数。初值 $cnt[0]=1$。

先计算一下有多少个可以横放的方格的数量 $x$，把 $cnt[j-1]\times x$ 加到 $cnt[j]$ 中。

如果目前是第一行，显然没有竖放的情况，跳过。否则由于是看本列和上一列，要想竖放骨牌必须要这两行两列都支持放竖的，如果可以，将 $cnt[j]+=cnt[j-2]$。

最后处理完cnt数组，将 $dp[i]+=dp[i-2]*cnt[n]$，但此时需要注意如果整列竖放是可行的话，要排除一次，因为在处理cnt数组的时候也把整列竖放的情况考虑了。$dp[m]$ 的值就是最后的答案。

## Code

```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const ll mod=1e9+7;
char s[1145][1145];
ll a[256][256],dp[256],cnt[256];
ll check(ll x,ll y)
{
	bool f1=((s[x][y]=='O')&&(s[x+2][y+2]=='O')),f2=((s[x][y+2]=='O')&&(s[x+2][y]=='O'));
	bool f3=((s[x+1][y]=='O')&&(s[x+1][y+2]=='O')),f4=((s[x][y+1]=='O')&&(s[x+2][y+1]=='O'));
	/*
	f1: f2: f3: f4:
	O.. ..O ... .O.
	... ... O.O ...
	..O O.. ... .O.
	*/
	if(s[x+1][y+1]=='O')
	{
		if(f1 && f2) return 5;//1
		else if(f1 || f2)
		{
			if(f1) return -3;//横3 
			else return 3;//竖3 
		}
		else return 1;//1
	}
	else
	{
		if(f1 && f2)//4/6/-6
		{
			if(f4) return -6;//横6 
			if(f3) return 6;//竖6 
			return 4;
		}
		else if(f1) return -2;//横2
		else if(f2) return 2;//竖2 
		else return 0;
	}
}
ll Dir(ll x)
{
	if(x==0 || x==1 || x==4 || x==5) return 3;
	else return (x>0 ? 1 : 2);
	//1:只能竖 2:只能横 3:均可 
}
int main()
{
	ll n,m,i,j;
	scanf("%lld %lld",&n,&m);
	for(i=0;i<=4*n;i++)
	{
		scanf("%s",s[i]);
	}
	ll x=1,y=1;
	for(i=1;i<4*n+1;i+=4)
	{
		y=1;
		for(j=1;j<4*m+1;j+=4)
		{
			ll S=check(i,j);
			a[x][y]=Dir(S);
			y++;
		}
		x++;
	}
	dp[0]=1;
	for(i=1;i<=m;i++)
	{
		ll tg=(n+1)%2;//n必须是偶数 
		for(j=1;j<=n && tg;j++) tg=a[j][i]&1;//必须都可以竖放 
		dp[i]=dp[i-1]*tg;
		if(i==1) continue;//此时不存在横放的情况 
		memset(cnt,0,sizeof(cnt));
		cnt[0]=1;
		for(j=1;j<=n;j++)
		{
			cnt[j]=cnt[j-1]*(a[j][i]&a[j][i-1]&2)/2;
			if(j==1) continue;
			bool v=a[j][i]&a[j-1][i]&a[j][i-1]&a[j-1][i-1]&1;
            if(!v) tg=0;//如果不存在能全部竖放的那就无所谓了 
            cnt[j]=(cnt[j]+cnt[j-2]*v)%mod;
		}
		dp[i]=(dp[i]+((dp[i-2]*(cnt[n]-tg))%mod))%mod;//如果存在全部竖放的tg一定是1，减掉即可 
	}
	printf("%lld",dp[m]);
	return 0;
}
```

---

